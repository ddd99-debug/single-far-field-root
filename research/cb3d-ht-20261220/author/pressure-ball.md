# A real pair of wall patches viewed from a fixed exterior ball

**Question.** For the original smooth three-dimensional soft obstacles with connected material, full connected embedded one-sided boundary and connected own exterior, can two distinct obstacles have identical full complex far fields for the one prescribed unit plane at fixed positive frequency? This author note studies the half-turn subproblem. Normalize \(k=1,\ p=e^{iz}\), \(R(x,y,z)=(-x,-y,z)\), \(B=RA\). Write \(U_D\) for the true total with outgoing correction and \(q_D=\partial_{\nu_D}U_D\) with the normal out of the material. By covariance \(U_B=U_A\circ R\). Put \(E\) equal to the unbounded common fluid component and \(W=U_A-U_B\) there. No identification of the two fields on a bounded common fluid component will be used.

The result has three parts. First, a geometric criterion forces analyticity on a **buried** patch. Second, for one buried control patch and its partner on the exposed wall of the same material, the full complex ball residual after any single linearized correction has an inverse power lower bound in the control norm. Third, there is an obstruction to nonlinear corrections of arbitrary amplitude on these patches under explicit conditions. None of the three requires that the difference chamber be nonresonant.

## 1. Configuration and conclusions

Use a local Euclidean box, with its half-turn image disjoint. In coordinates \((y,t)\in\mathbb R^2\times\mathbb R\) after a rigid motion, consider the two graphs
\[
              \Sigma:\ t=f(y),\qquad H:\ t=g(y)< f(y).
\]
These are respectively the walls of \(B\) and \(A\), over a connected disk with margin. Both materials are on the lower side. The open band above \(\Sigma\) in this box is in \(E\), and the band between is in \(G_A\). The box contains a fixed exterior strip above \(\Sigma\) and some clear space below \(H\). All such assertions concern this box only. We allow a smaller disk with margin in every use. Controls on \(A\) are on \(H\) and \(R\Sigma\). Thus \(B\) automatically has the rotated controls on \(RH\) and \(\Sigma\).

Assume \(f\) is real analytic on the enlarged disk. Its local zero-Dirichlet continuation depth is any positive \(\delta\) given by §2 below, on a disk still containing the entire test region. Every solution above this graph with zero trace on the graph extends analytically into \(f-\delta<t<f\). We assume
\[
                     0<f(y)-g(y)<\delta
\]
with strict margins on compact disks in use. The depth is a geometric number, independent of frequency and of the solution. In particular the distance need not be small in wavelengths.

**A. Necessary regularity.** If the full far fields match, \(g\) is analytic throughout this region. In fact \(U_A\) on the band is the continuation of \(U_B\) there from the exterior strip. It is crucial here that the local fluid above both faces is in \(E\). One cannot use a hidden common fluid as that strip without more information.

**B. Test of the full linearized residual.** Now take \(g\) analytic. Fix a closed ball \(C\Subset E\), of positive radius \(r<\pi\), outside the control box and its image; allow also any fixed such ball with no contact with the two walls. Let \(W\not\equiv0\) in \(E\). Take smooth real normal speeds \(h\) on \(H\) and \(b\circ R\) on \(R\Sigma\), supported over a fixed compact subdisk strictly inside the analytic region. Let \(V\) be the outgoing solution in \(G_A\) with data \(-h q_A\) on \(H\), \(-(bq_B)\circ R\) on \(R\Sigma\), and zero elsewhere. This is the physical Eulerian derivative for those two real shapes. It follows by pulling back a deformation compactly supported near the wall in the truncated exterior problem with exact outgoing condition, differentiating the stable inverse, subtracting the transport, and differentiating the zero trace. The total plane is fixed. Define
\[
 \begin{split}
 Z&=W+V-V\circ R,\qquad \epsilon=\|Z\|_{L^2(\partial C)},\\
 M&=1+\|h q_A\|_{L^2(H)}+\|b q_B\|_{L^2(\Sigma)}.
 \end{split}
\]
There are \(c>0,\ P>0\) depending on the fixed configuration, ball and subdisk such that
\[
                            \epsilon\ \ge\ c M^{-P}.                       \tag{B}
\]
The estimate holds even for two unrestricted complex Dirichlet loads on the indicated supports, using their norms in \(M\). Thus it does not presume collinearity of the two true pressure phases. In particular unbounded inverse amplification is necessary to approach zero from a fixed mismatched center in this linearized experiment. No lower bound uniform over varying geometries is asserted.

**C. Nonlinear test.** Still take \(g\) analytic. Change the two graphs to \(g+u\) for \(A'\) and \(f+v\) for \(B'=RA'\). Here \(u,v\) denote vertical changes, not linearized speeds. Assume
\[
                    g+u<\min(f,f+v)
\]
and the same marked graph and channel conditions in the box for the new walls, including the band through the original \(\Sigma\) down to the new \(H\) in \(G_{A'}\). In particular the strip above the new \(\Sigma\) is connected to infinity in the common fluid. Require \(u\) and \(v\) each to have a point of vanishing infinite jet in the open test disk, possibly different points. No smallness is required, and the new \(H\) need not all lie within depth \(\delta\). Then a half-turn match forces
\[
                              u=v\equiv0                                    \tag{C}
\]
on this connected disk. Consequently an initial mismatch cannot be corrected by any changes confined to the two stated patches with the marked graph and channel conditions, however large. If other patches are changed as well, (C) remains a local constraint and has no conclusion about those other changes.

In (A)–(C) no global star-shapedness, joint source ball, finite modal truncation or full-wall analyticity is needed. The only ball used for testing is in the actual fluid.

## 2. Two analytic facts and their bounds

Here are details establishing the continuation and test estimates used below.

**Homogeneous Dirichlet continuation.** In a graph box having an analytic graph and a strip of positive height on its upper side, any Helmholtz solution with zero Dirichlet trace extends across the graph on smaller boxes. The depth and the complex chart radii are bounded below in terms of the box margins, height and uniform real analytic bounds on the graph. Bounds in value on these neighborhoods are constant times the \(L^2\) norm in the given upper box. The constant, unlike the depth, may depend exponentially on the frequency times the box scale.

Indeed lift \(u(X)\) to the harmonic function \(e^{ks}u(X)\) in a fourth coordinate \(s\), and use a box in this coordinate of comparable physical width. Rescale to unit size and flatten the graph by vertical translation. In the new coordinates \((y',t')\), with \(y'\) including the extra coordinate, the equation has divergence form with a real uniformly elliptic analytic matrix \(A(y')\) independent of \(t'\), and zero boundary data at \(t'=0\). Write \(Q_r^+\) for a concentric upper half box of size \(r\), and let \(N\) be the lifted \(L^2\) norm on \(Q_1^+\). The derivative bounds on the matrix are \(C H^j j!\). Let
\[
             T_m(r)=\max_{|\alpha|=m}
               \|\nabla D_{y'}^\alpha u\|_{L^2(Q_r^+)}
\]
using \(u\) also for the lift. Up-to-boundary smoothness follows from smooth homogeneous Dirichlet regularity. Testing differentiated equations against the differentiated function times a squared cutoff gives
\[
 T_0(r)\le C N/(1-r),\qquad
 T_m(r)\le C\left[\frac{T_{m-1}(r+d)}d+
              \sum_{j=1}^m {m\choose j}H^j j!T_{m-j}(r+d)\right] .
\]
Indeed the commutators are divergences of \(D^j A\,\nabla D^{m-j}u\), and tangentially differentiated traces are zero. For \(m\ge1\) take \(d=(1-r)/(m+1)\). Induction gives
\[
                  T_m(r)\le C_0 N K^m m!(1-r)^{-m-1}.
\]
After division by the asserted bound the first term costs \(O(1/K)\) and the sum costs \(O(\sum_{j\ge1}(H/K)^j)\), since \((1+1/m)^m\le e\).

On a fixed smaller box solve the equation for \(\partial_{t'}^2 u\) as a sum of derivatives of order at most two with at most one normal derivative, with analytic coefficients independent of \(t'\). For total order \(m\) and normal order \(j\) this gives bounds \(C_1 N L^m D^j m!\) in \(L^2\), by induction in \(j\) simultaneously for all \(m\). The cases \(j=0,1\) follow from \(T_m\) and \(N\). In the recurrence the terms with \(a\) tangential derivatives on coefficients cost at most a constant times \((H_1/L)^a/D\) relative to the proposed bound, by
\({m\choose a}a!(m-a)!=m!\). Take \(L\) and then \(D\) sufficiently large. Upgrading by the \(H^3\) bound in four dimensions costs only a further geometric factor in the derivative order. The resulting uniform factorial maximum bounds give convergent Taylor series in a uniform complex radius, agreeing on the upper side by Taylor's theorem. The series glue across smaller boxes by uniqueness. This proves the claim after restriction to the added coordinate zero. In particular on a family of geometrically similar graph boxes of physical size \(a\) with uniform analytic bounds after scaling, the physical depth is at least \(c_0 a\) independently of the scaled frequency.

**Analytic test with prescribed normal derivative.** On any compact subdisk of an analytic graph, given an analytic \(L(y)\) with a common complex radius and bound, there is a uniform thin strip on its fluid side with a solution \(T\) of \((\Delta+1)T=0\) having \(T=0\), \(\partial_\nu T=L\) on the graph. The function and its first derivatives there have uniform bounds. To see this flatten by vertical translation. The zeroth and first Taylor data in the vertical coordinate are \(0\) and \(L/\sqrt{1+|\nabla f|^2}\) when \(\nu\) is upward, with the sign reversed for downward. The normal recurrence just used, now applied to the original equation including its zero order term, gives the same derivative factorial bounds, starting with the two analytic data at the graph. The Taylor series and all derivatives of fixed order converge in a uniform strip and satisfy the equation by the recurrence. This argument only requires analytic data for the **test**, not for either input speed.

We will also use the following elementary propagation estimate. A family of real analytic functions bounded by \(C M\) on fixed complex neighborhoods of a connected real chart, and bounded by \(\eta\le M\) on a fixed open subregion, is bounded on any fixed compact part reached in that chart by
\[
                             C' M^{1-\alpha}\eta^\alpha,\quad \alpha>0.       \tag{P}
\]
A chain of overlapping charts gives the same form of estimate. For a proof cover a fixed connecting path by small real cubes. Enlarge a cube by a factor two about its center. A polynomial of degree \(n\) has maximum on the larger cube at most \(A^n\) times that on the smaller one, for \(A\) depending only on dimension. Use equally spaced interpolation in each coordinate, bounding the sum of the Lagrange factors by \(C^n n^n/n!\) in that coordinate. Approximate by a Taylor polynomial at the center on the larger cube. The analytic neighborhoods allow the remainder bound \(C M(2A)^{-n}\) there by taking the cubes sufficiently small. Thus one step costs \(C(A^n\eta+2^{-n}M)\), giving (P) by balancing the two terms, and a finite chain suffices. The same argument works for complex-valued functions of real variables. In open fluid sets, interior estimates on a slightly larger compact part give the same type of bound on derivatives of fixed order of a Helmholtz solution. Uniform interior analytic estimates themselves follow for example by the harmonic lift and the ball Poisson formula.

## 3. Buried analyticity and nonlinear rigidity

Suppose the far fields match. Rellich's theorem and unique continuation give \(U_A=U_B\) in \(E\). Continue \(U_B\) analytically through the top face as in §2. It agrees with \(U_A\) in the fluid between the two graphs by unique continuation. Its trace on \(H\) is zero by continuity. This continuation is nontrivial: otherwise the total field vanishes on an open fluid set, contradicting the plane plus a decaying outgoing field.

For completeness, a smooth hypersurface lying in the zeros of a nontrivial real analytic scalar function is analytic, even at a multiple zero. Use a nonzero real component of the continued field. At a graph point tilt the vertical direction, if needed, to be transverse to the smooth graph and nonzero for the first nonzero homogeneous Taylor polynomial of the analytic function. Locally its zeros are described by a monic polynomial in that vertical variable with analytic coefficients in the other variables. This special preparation follows by taking a small complex vertical circle enclosing only the central zero at the base point, keeping the circle zero-free for nearby complex base points, and obtaining power sums of the enclosed zeros with multiplicity by the argument principle. Newton's identities give the coefficients.

Restrict a smooth root of this polynomial to any real line in the base. It is analytic along the line. Here is a proof at any parameter value on that line. In the field of meromorphic germs of the parameter, replace the polynomial by its monic square-free part, using the gcd with its derivative. Away from the base parameter in a sufficiently small punctured disk its roots are precisely the distinct original roots, by the polynomial factorizations and nonzero discriminant. They are uniformly bounded by the original monic coefficients. Continuation around the puncture is a permutation, so after a finite power substitution each branch is single valued and extends holomorphically through zero by boundedness. A continuous selected root chooses just one branch on each real half interval since distinct branches cannot intersect there. Its convergent fractional power expansion on each side has only integral powers by smoothness, and the ordinary Taylor coefficients agree across the point. This proves the one-dimensional claim.

To see joint analyticity at the base point, let \(P_j(\xi)\) be the degree \(j\) homogeneous Taylor term of the smooth root in a direction \(\xi\). On a closed ball of directions, every point lies in some closed set \(\{|P_j|\le N^{j+1}\ \forall j\}\) with integer \(N\ge1\), by line analyticity. Baire gives such a bound on an open cube. Polynomial interpolation as in §2, also valid into a fixed complex cube by the same Lagrange bound, gives exponential bounds in \(j\) on the complex unit cube, with a larger base. Homogeneity now gives a convergent Taylor series near the base point. Its restrictions to lines agree with the smooth root first as germs, then along the local intervals by one-dimensional analyticity at each point. Thus it is the smooth root. Returning to the original graph coordinates by the analytic inverse function theorem proves (A).

For (C), suppose there is a match after the changes. The actual \(U_{A'}\) is analytic through the original \(\Sigma\) and vanishes on the new graph \(f+v\) by equality in the exterior strip. Because \(v\) has a vanishing infinite jet somewhere, the analytic function \(U_{A'}(y,f(y))\) is flat there. It vanishes identically on the connected original patch. A smooth zero graph touching an analytic zero graph to infinite order cannot then split from it. One can use the preceding smooth-root argument, or see this directly. In coordinates with the analytic graph at zero, wherever \(v\ne0\) one has
\[
        \partial_t U_{A'}(y,0)
        =-v(y)\int_0^1(1-s)\partial_t^2 U_{A'}(y,sv(y))\,ds.
\]
If the flat point lies in the closure of \(v\ne0\), differentiation on that open set and passage to the point give zero full tangential jets for the first derivative there. The trace already vanishes. The equation determines all higher normal jets, contradicting nontrivial analyticity. Thus \(v\) vanishes on a neighborhood, and the same argument at any boundary of that open zero region propagates equality. This proves \(v=0\).

Now the actual \(U_{B'}\) vanishes on the original analytic \(\Sigma\) and has the same exterior strip available there. Its analytic continuation reaches the whole original \(H\), irrespective of the load elsewhere. At the flat point of \(u\) and on a neighborhood thereof, the altered inner graph is also within reach. On the open slab up to that graph the continuation agrees with \(U_{A'}\) and hence vanishes on the altered graph. Its trace on the original \(H\) is analytic and flat at the chosen point, hence zero throughout the disk. The preceding no-splitting argument applies wherever \(u\) is flat, as in each such neighborhood the new graph is again within reach. This proves \(u=0\) by connectedness. The reasoning only uses uniform access to the upper strip and the original graphs. It does not assume that a field defined only outside \(A'\) extends through arbitrary deep portions of that material.

## 4. The power bound on the fixed ball

Write
\[
       T_A=U_A+V,\qquad T_B=T_A\circ R,\qquad Z=T_A-T_B .
\]
The norms and supports are as in §1. We give details of the estimates to avoid inferring a bounded inverse from two scalar control directions.

*Preliminaries.* On fixed compact parts of the exterior, \(T_A,T_B\) and their interior analytic extensions in local charts are bounded by \(C M\) in the respective domains. Their local \(L^2\) norms up to the boundary are also bounded by \(C M\). One way to obtain the latter estimate is transposition: test against a compactly supported \(L^2\) load in a fixed truncation, solve the zero Dirichlet exterior inhomogeneous problem with this load and outgoing condition, and apply the bilinear Green identity. The outgoing-outgoing term at infinity is zero. The local \(H^2\) bound on the test solution, from the fixed truncated inverse with exact radiation condition followed by boundary regularity, controls its normal derivative in \(L^2\). Hence the pairing is bounded by the \(L^2\) norm of the boundary data times the load norm. These facts also follow from the exterior Green kernel \(G_A\) with \((-\Delta-1)G_A=\delta\). In the material-outward normal convention put \(P_A(X,Y)=\partial_{\nu_A(Y)}G_A(X,Y)\), so that the solution with Dirichlet data \(d\) is
\[
                         \int_{\partial A}P_A(X,Y)d(Y)\,dS_Y .
\]
For \(X\) in the fixed ball or its reflected ball, this kernel in \(Y\) on either analytic control patch has a common complex radius and bound, by applying §2 to the homogeneous zero-trace Green solution near that patch. Local bounds there are uniform, since the poles are separated on compact sets. For example subtract the free fundamental solution and use the fixed exterior inverse on its smooth wall traces.

The condition \(r<\pi\) gives a bounded ball Dirichlet inverse at frequency one. The first Dirichlet eigenvalue is \(\pi^2/r^2\) by the radial ground state. Thus on a smaller ball the norm of \(Z\) in maximum is \(O(\epsilon)\), using the same transposition estimate on the ball and interior regularity. If \(\epsilon=0\) this also proves that \(Z=0\) in \(E\). For the nonlinear physical test \(Z=W\) the ball condition is therefore equivalent to equality of the full complex far fields, with the converse by Rellich. No ball radius will be varied.

We may assume \(\epsilon\le M\). In the rest of this proof, a quantity is called *small* when it is bounded by
\[
                         C M^{1-\alpha}\epsilon^\alpha
\]
for some constants \(C<\infty,\ 0<\alpha\le1\) depending only on the fixed configuration. Finite sums, bounded linear tests, and propagation by (P) retain this form, possibly with a smaller exponent. On every fixed compact part of \(E\) the field \(Z\) and its first derivatives are small by propagation from the smaller ball. Compact sets are reached by finitely many fixed overlapping neighborhoods in \(E\). Where a difference extends analytically through a wall with a \(C M\) bound, propagation includes smaller compact parts of that extension.

*Remove the exposed control.* On a slightly enlarged disk enclosing the supports take a column above \(\Sigma\), leaving a lateral buffer disjoint from the support of \(b\). On the buffer \(T_B\) has homogeneous Dirichlet data and hence extends through \(\Sigma\) with bound \(C M\), while \(T_A\) is already analytic across it. It follows that \(Z\) is small up to and across the bottom in the buffer, including first derivatives on smaller such sets. On this buffer the trace of \(T_A\) equals \(Z\). The trace of \(T_A\) on all the original \(\Sigma\) in use is analytic with a \(C M\) bound on a fixed complex neighborhood, due to the strictly positive distance to \(A\). Therefore the trace of \(T_A\) is small throughout the smaller disk by (P).

For any family of tests \(L\) on this disk with fixed analytic radius and bound, we claim that
\[
                           \int_\Sigma b q_B L\,dS
                      \quad\text{is small}.                                \tag{1}
\]
Here and below integrals use just the analytic patch containing the support. Choose the sides of the column within the buffer and its top at a fixed sufficiently small positive height above the bottom. Use the analytic test of §2 with zero trace and normal derivative \(L\) at the bottom, choosing the bottom outward normal of the column. Green's second identity between this test and \(Z\) controls the bottom integral of \(ZL\) by the side and top integrals. The side values and derivatives of \(Z\) are small even down to the bottom by the buffer estimate, and the top lies in a compact interior subset of \(E\). Thus the bottom integral is small. As \(Z|_\Sigma=T_A|_\Sigma+b q_B\), (1) follows. The height is fixed for the whole test family.

In (1) take \(L(Y)=P_A(X,RY)\), with \(X\) in a fixed smaller observation ball or its image. This bounds the entire exposed contribution \(V_b(X)\) by a small quantity. Put \(V_h=V-V_b\) and
\[
      T_A^h=U_A+V_h,\qquad T_B^h=T_A^h\circ R,\qquad Z^h=T_A^h-T_B^h .
\]
Now \(Z^h\) is small in the smaller ball, and the same global \(C M\) bounds hold for the individual fields.

*Remove the hidden control.* The whole upper graph now has homogeneous Dirichlet data for \(T_B^h\). Continue it through \(\Sigma\) to the strip reaching \(H\), with bound \(C M\) by §2. In the strip above \(H\) subtract this continuation from \(T_A^h\); the difference is small on compact interior parts by propagation from \(E\). On an \(H\) buffer outside the support of \(h\), \(T_A^h\) has zero trace and extends through \(H\), so there the difference is small up to and through the bottom. The continued \(T_B^h\) therefore has small trace on this buffer, and by analyticity along the original \(H\), small trace throughout the smaller disk. Repeat the column test with bottom \(H\) inside this strip, using the difference just described, whose trace at the bottom is \(-h q_A-T_B^h|_H\). This proves
\[
                              \int_H h q_A L\,dS
                      \quad\text{is small}                                 \tag{2}
\]
for the same type of analytic tests. Taking \(L(Y)=P_A(X,Y)\) shows \(V_h\) small on the smaller ball and its image.

Consequently \(W\) itself is small on the smaller ball. Some fixed point there has \(|W|=w_0>0\), since \(W\not\equiv0\) on \(E\). We obtain
\[
                   0<w_0\le C M^{1-\alpha}\epsilon^\alpha .
\]
Decreasing \(\alpha\) if necessary gives (B). The argument tests the **whole** complex trace, including all high modes. The estimate gives no right inverse for a chosen finite band and uses no extrapolation of such an inverse. At zero residual the first trace identity actually forces \(b q_B=0\) on the patch, and then the second forces \(h q_A=0\). With continuous speeds this gives \(b=h=0\) since a true pressure cannot vanish on an open part of its own zero wall by Cauchy uniqueness.

## 5. The real phases and the full spectral tail

There is actual pointwise real rank two at suitable interior observations, even though (B) holds. This is useful for distinguishing a phase problem at a single observation from the obstruction for the whole ball.

First take any real smooth hidden speed with \(h q_A\ne0\) as a function, supported in an arbitrarily prescribed open subdisk of the control region. Such a speed exists by Cauchy uniqueness. The response \(K_h=V_h-V_h\circ R\) cannot vanish identically in \(E\). Otherwise apply the hidden-control argument at zero residual with no background field at all: the homogeneous upper continuation and its identically zero trace on the hidden buffer force \(h q_A=0\). Thus \(K_h\) is nonzero on a dense open subset of \(E\).

On any prescribed open exposed subpatch of \(R\Sigma\), there is a point \(Y\) with \(q_A(Y)\ne0\) and \(\Im(D_a q_A/q_A)(Y)\ne0\) for a tangential vector \(a\). Indeed a constant phase on an open subset would give zero Cauchy data there for a nonzero fixed real projection of \(U_A\). Its vanishing throughout \(G_A\) contradicts the same real projection of \(e^{iz}\) at infinity plus an \(O(1/|x|)\) correction. Define the exposed response kernel
\[
          K_Y(X)=-q_A(Y)\,[P_A(X,Y)-P_A(RX,Y)].
\]
Take \(X_t=Y+t\nu_A(Y)\) and \(Y_t\) on the same exposed surface with \(Y_0=Y,\ \dot Y_0=a\). At \(X_t\) the two bracketed factors corresponding to \(Y,Y_t\) have positive real parts asymptotic respectively to
\[
              (2\pi t^2)^{-1},\qquad
              (2\pi t^2)^{-1}(1+|a|^2)^{-3/2}.
\]
Their imaginary parts are bounded. To justify this, blow up the local real Dirichlet Green function at scale \(t\). In a fixed truncation it is the Laplace Dirichlet Green function plus a uniformly bounded correction in value near the patch, since the Laplace kernel is bounded by \(1/(4\pi|X-Y|)\) with uniform \(L^2\) norm for a moving pole. The Helmholtz correction has this \(L^2\) load, smooth bounded outer data on the distant truncation and zero wall data, hence a uniform local \(H^2\) bound. After rescaling, the kernel multiplied by \(t\) therefore converges to the decaying Laplace half-space Green function: local compactness off its pole and up to the boundary follows by elliptic estimates, the pole is fixed in the distributional limit by local integrability, and uniqueness follows by reflection. Taking normal derivatives gives the two real asymptotics. The imaginary part of the Green kernel near the wall has no point source. For a pole in the collar it solves the homogeneous equation in the other variable with zero trace and a uniform local value bound by the same correction estimate, hence a bounded first derivative there. The reflected evaluation point \(RX_t\) remains in a compact fluid set, separated from the exposed patch.

It follows that the imaginary part of \(K_{Y_t}(X_t)/K_Y(X_t)\) divided by \(t\) tends to
\[
              (1+|a|^2)^{-3/2}\Im(D_a q_A/q_A)(Y)\ne0 .
\]
Indeed the ratio of the bracketed factors has imaginary part \(O(t^2)\). Fix one sufficiently small \(t>0\). The two kernels are real linearly independent in value on a dense open part of \(E\), since their real determinant is real analytic there and nonzero at \(X_t\). Choose an interior point of the observation ball in this part with \(K_h\ne0\). At least one of the two exposed kernels is real linearly independent of \(K_h\) at that point. An ordinary real smooth unit-mass bump sufficiently close to the corresponding exposed point retains this independence by continuity of the Poisson integral. Evaluation at the chosen interior point is itself a bounded linear functional of the full complex sphere trace by the ball inverse. Thus two true real controls can cancel the complex residual of **one** such functional exactly. This argument depends on the actual pure plane and does not promise the same statement for an arbitrary incident superposition.

For the tail, let \(X_0\) be the ball center. Choose \(r'>r\) with \(r'<\pi\) and \(\overline{B(X_0,r')}\Subset E\). On that larger sphere \(Z\) is bounded by \(CM\). Its angular coefficients at \(r\) are those at \(r'\) multiplied by \(j_\ell(r)/j_\ell(r')\), since the regular radial solution is the spherical Bessel function. No denominator vanishes by ball uniqueness. The estimate
\[
       j_\ell(t)=\frac{t^\ell}{(2\ell+1)!!}
                          \left(1+O((\ell+1)^{-1})\right)
\]
is uniform on the fixed positive radial interval, directly from the series with successive absolute term ratio \(t^2/[2(j+1)(2\ell+2j+3)]\) after term \(j\). Orthogonality therefore gives
\[
             \|\Pi_{>N} Z\|_{L^2(\partial C)}
                   \le C_2 M (r/r')^{N+1}.
\]
In particular a budget \(M\) and (B) imply that already a cutoff \(N\le C_3+C_4\log M\), chosen with the tail at most \(cM^{-P}/2\), detects a nonzero residual of norm at least \(cM^{-P}/2\) in the retained block. The constants are fixed by the ball and the center geometry and pressure. This is an existence estimate for the cutoff, not a floating-point certificate or a claim that a fixed finite block determines the obstacle.

## 6. Actual input geometries, pressure, and limitations

Take the true thick toroidal band of spectrum-band.md, in particular its plateau (D) with \(L=(9/5)a\). On a fixed small angular rectangle about \((\theta,\phi)=(0,\pi/2)\), the upper and lower walls \(s=a\pm(\pi/2)(1+a^{-2}\sigma(\theta))\) are analytic. In coordinates scaled by \(a\) they converge on a uniform complex neighborhood to the same circular tube since the finite parameter box is bounded and \(9/5+\cos\theta\) stays away from zero there. Orthogonal projection onto the tangent plane of the limiting tube at the center is a graph chart for both on a smaller rectangle with uniform analytic bounds: the projected differential of the limiting parametrization is invertible, and the analytic local inverses exist on a uniform smaller box by the inverse function theorem, or by contraction after subtracting the central differential. The heights differ by \(O(a^{-1})\) in scaled variables, and their strict ordering follows from the nested minor radial graphs in this rectangle. There is an upper fluid strip of height bounded below on this scaled chart. The continuation depth in physical coordinates is at least \(c_0 a\), so both graphs satisfy §1 for sufficiently large finite \(a\). The centered chamber thickness is approximately \(\pi\) in physical units and the two patches are separated from the seams. The controlling disk and its buffer can be chosen inside the rectangle. A ball of radius one at \((0,4a,0)\) is in the exterior with a channel to infinity for large \(a\), as is its rotated image.

Choose a finite sufficiently large member at the exact two-dimensional level constructed in spectrum-band.md. For the statement that this particular center has \(W\ne0\), one may use the independent mechanism of beam.md, which detects the failure of the prescribed incoming component even at the exact level. Then (B), (C), and §5 apply to that finite center. This application is conditional only on the cited band and beam arguments; the analytic and transfer proofs in §§1–5 do not use those arguments. Arbitrary fixed finite collections of separated such pairs of control disks can be treated by the same proof if the collars and their reflected boxes are disjoint. First test all the exposed disks, remove their contributions on the ball, then continue through the upper disks and test all the hidden disks. This allows additional shape controls for paying spectral constraints inside the chosen collection.

There is also a way to use the geometry without a beam estimate. Leave the upper graph fixed and add a small smooth compact perturbation on a different hidden subdisk within the continuation range. Make the perturbation nonzero and flat on the boundary of its support. Keep the test disk and buffer untouched. The perturbed hidden graph is nonanalytic at a support boundary, so (A) gives \(W\ne0\), regardless of the eigenvalue. The new obstacle is still legal by a sufficiently small supported ambient diffeomorphism, and the paired graphs remain strictly ordered with the same fluid channel. To keep the true isolated double level at a fixed finite starting band one may use three compensating velocities on a further hidden disk, keeping all three disks disjoint. Indeed the products of the two real conormals there give independent Hadamard rows. A real quadratic relation would make the conormal ratio constant on an open subdisk where one conormal is nonzero, contradicting linear independence by boundary Cauchy uniqueness. Choose three real smooth supported velocities yielding an invertible three by three matrix. The pullback of the energy and mass forms under smooth deformations supported away from the edges gives a smooth two-dimensional isolated spectral projection by the resolvent contour. Its real symmetric reduced matrix in a smooth orthonormal frame has derivative the Hadamard matrix, by differentiating the forms and integration by parts on the support where the wall is smooth. The implicit function theorem keeps that matrix equal to the identity under sufficiently small perturbation of the separate hidden disk. On \(A\) each changed hidden patch induces only the corresponding \(RH\) changes on \(B\), off the local outer patch. The local analytic obstruction persists, since its support boundary did not move during compensation. This gives true finite-scale double levels with a hidden nonanalytic defect, not a supply of solutions of (T).

What remains is substantial. If a candidate has an analytic continuation of its opposite Dirichlet wall reaching the inner graph, (A) demands an analytic zero there but does not prohibit it. A whole-wall update without an untouched buffer, with no flat interior points, need not satisfy (B) or (C). Nor is an arbitrary passage from a nonanalytic or distant outer wall to an inner one justified. We have no actual center for which summably bounded real corrections force the fixed sphere residual to vanish.
