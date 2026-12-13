# Proposition 424. A continued plane-subtracted derivative recovers the total through a quadratic inward tangency

## statement

Let \(U\) be an actual total, \(x_0\) on its smooth physical wall with \(\partial_\nu U(x_0)\ne0\), \(n\) a unit tangent there, and suppose the line through \(x_0\) parallel to \(n\) has contact of order two. For any real \(\kappa\ne0\), if
\[
                          (\partial_n-i\kappa)U
\]
extends real analytically through the point from the fluid, so does \(U\). This includes the case that the tangent line **enters material on both sides**, where direct integration along the line is unavailable. In particular one may use the outgoing derivative with \(\kappa=k n\cdot d\) whenever \(n\cdot d\ne0\). No symmetry of the two sides of the grazing line is assumed.

## proof

Write \(x=(b,t)\), \(t\) parallel to \(n\), and take the point to be zero. Set \(f=e^{-i\kappa t}U\), \(l=k^2-\kappa^2\). Then
\[
                 (\Delta_b+\partial_t^2+2i\kappa\partial_t+l)f=0,\qquad
                 f_t\text{ extends analytically}.
\]
If the line runs in the fluid on either side, start at a nearby interior point of that line and integrate the extended derivative. This gives an analytic function on a box across zero agreeing on an interior open set, hence on the connected local fluid side after shrinking, by identity. This argument applies also at any nontangency.

In the remaining case write \(b=(x_1,x_2)\), with \(x_1\) pointing into the fluid at zero. The side is \(x_1>\phi(x_2,t)\) with \(\phi_{tt}>0\) locally. The minimum \(\psi(x_2)=\phi(x_2,T(x_2))\) is smooth by the implicit function theorem. For \(x_1>\psi(x_2)\) near the edge the fluid interval is
\[
                    t_\pm=m(b)\pm\sqrt{r(b)},\qquad
                    r>0,\qquad r|_{x_1=\psi}=0 .
\]
Both \(m,r\) are smooth up to that edge and \(\nabla r(0)\ne0\). In fact \(\phi-\psi=(t-T)^2 a(x_2,t)\) with smooth positive \(a\) by Taylor's formula. Invert \(z=(t-T)\sqrt a\) smoothly in \(t\), then evaluate at \(z=\pm\sqrt{x_1-\psi}\). The even part of the inverse and its odd part divided by \(z\) are smooth in \(z^2\) up to zero, by Taylor expansion to arbitrary order with derivative remainders. This gives the assertion, with \(r/(x_1-\psi)>0\) also at the edge.

Choose an analytic \(H\) solving the same drift equation with \(H_t=f_t\). Indeed integrate the analytic derivative first. The drift residual is independent of \(t\), since the extended derivative solves the drift equation by identity. Remove that residual by solving the analytic two-dimensional inhomogeneous equation \((\Delta_b+l)h=\mathrm{residual}\) locally, for example by the analytic Cauchy theorem with zero Cauchy data on \(x_1=0\). Then \(f=H+c(b)\) throughout the intervals with \((\Delta_b+l)c=0\). In particular
\[
             H(b,t_+)=H(b,t_-)=-c(b).
\]
At zero \(H_t=0,\ H_{tt}\ne0\), by differentiating the wall trace twice along \(t\), using \(\phi_t=0,\ \phi_{tt}\ne0,\ f_{x_1}\ne0\).

Use a complex analytic variable \(s\) and solve
\[
       \frac{H(b,M+\sqrt{s})-H(b,M-\sqrt{s})}{2\sqrt{s}}=0
\]
for \(M=M(b,s)\), with \(M(0,0)=0\). This is an analytic equation by the even series, with derivative \(H_{tt}(0,0)\) in \(M\). In general \(M\) is complex even for real arguments. Let \(J(b,s)\) be the half sum of the same two values evaluated at this center. The actual wall gives
\[
       M(b,r(b))=m(b)\in\mathbb R,\qquad J(b,r(b))=-c(b).
\]
Put \(T_0(b)=M(b,0)\), \(Q(b)=H_{tt}(b,T_0(b))\). Then
\[
 H_t(b,T_0)=0,\quad J_s(b,0)=Q/2,\quad
 M_s(b,0)=-H_{ttt}(b,T_0)/(6Q).
\]

First suppose the real analytic function \(L(b,s)=\Im M(b,s)\) on real arguments is not identically zero as a germ. We give details of why the one-sided solution \(r\) of \(L(b,r)=0\) is analytic through zero. It is already analytic on the interior side: there both endpoints are transverse, so integrating the continued derivative gives an analytic \(f\) through each endpoint. By shrinking, the physical pressure stays nonzero, so the endpoints are analytic by the implicit function theorem.

Along an open arc of strictly inward ray directions \(v\), the analytic germ \(L(tv,s)\) is nonzero, by taking a first nonzero homogeneous coefficient in the \(b\)-expansion of one of the \(s\)-coefficients. Along each such ray the smooth one-sided root has convergent Taylor series equal to the root near zero. Here is an elementary verification. Write \(B(t,s)=L(tv,s)\), and \(g\) for the formal Taylor root with \(g(0)=0\). Some least \(j\ge1\) gives \(\partial_s^j B(t,g(t))\ne0\) as a formal series, since the substitution \(s\mapsto s+g(t)\) is formally invertible. Put \(C=\partial_s^{j-1}B\) and let \(p\) be the order of \(C_s(t,g(t))\). Choose \(N>p\) and the truncation \(g_0\) of \(g\) in degrees below \(N\). Then
\[
              t^{-N-p} C(t,g_0(t)+t^N Z)
\]
is analytic near \(t=0\) and the constant term of the formal tail \(Z=(g-g_0)/t^N\). Indeed the linear coefficient of \(Z\) before division has order \(N+p\), higher coefficients have orders at least \(2N\), and the constant coefficient has order at least \(N+p\) by the formal equation. At \(t=0\) this is a nonconstant affine equation, proving convergence by the analytic implicit function theorem. The original smooth root cannot differ flatly from this analytic root. In the expansion of \(B\) around the analytic root the first nonzero coefficient has finite order in \(t\) and dominates all further terms after dividing out the corresponding power of the flat difference wherever that difference is nonzero.

The homogeneous Taylor polynomials \(P_j\) of \(r\) thus satisfy \(|P_j(v)|\le M^{j+1}\) on a common open subarc with some finite \(M\), by Baire on a closed subarc and the countably many integer bounds. This bounds their coefficients exponentially: in rotated coordinates \(P_j(1,t)\) is bounded exponentially on a fixed interval by homogeneity. Its expansion in Chebyshev polynomials after mapping the interval to \([-1,1]\) has coefficients bounded by twice that supremum by cosine orthogonality, and the recurrence bounds the polynomial coefficients exponentially as well. The Taylor series therefore converges on a disk. It agrees with \(r\) along the inward rays of this subarc, first on short ray intervals and then to a common small radius by interior analyticity. Interior identity on the connected local side proves extension. This ray argument uses the idea of the polynomial graph reduction of reference 2094, here for a one-sided smooth root of an analytic equation with a possibly singular edge. It gives \(c=-J(b,r(b))\) analytically across the edge.

It remains that \(M\) is real on **all** nearby real arguments. In particular \(T_0\) is real analytic and \(H_{ttt}/Q\) real on the critical graph. Applying the transverse Laplacian to \(H_t(b,T_0)=0\) and using the drift equation for \(H_t\) gives
\[
 (1+|\nabla T_0|^2)H_{ttt}
          =2\nabla T_0\cdot\nabla Q+Q\Delta_bT_0-2i\kappa Q .
\]
Consequently
\[
 \nabla T_0\cdot\Im(\nabla Q/Q)=\kappa,\qquad
                (\Delta_b+l)J(b,0)=-Q(1+|\nabla T_0|^2).                \tag{424.1}
\]
The second formula follows by differentiating \(H(b,T_0)\) twice, using \(H_t=0\) there.

Divide \((\Delta_b+l)J(b,r(b))=0\) by \(J_s\ne0\), denoting
\[
   A=\Im(\nabla_b J_s/J_s),\quad R=\Im(J_{ss}/J_s),\quad
   C=\Im((\Delta_b+l)J/J_s)
\]
where all \(b\)-derivatives in these coefficients hold \(s\) fixed. Its imaginary part is
\[
             C(b,r)+2A(b,r)\cdot\nabla r+R(b,r)|\nabla r|^2=0 .
\]
At the edge point zero, \(C=0\) and \(\nabla T_0\cdot A=\kappa\ne0\) by (424.1). The vector \(a=A+R\nabla r\) cannot vanish there, since then the equation forces \(R|\nabla r|^2=0\) and hence \(A=0\). Differentiating the imaginary equation in each of the two spatial directions determines \((\nabla^2 r)a\) as an analytic function of \((b,r,\nabla r)\). The real equation determines \(\Delta_b r\) in the same way. A symmetric two-by-two matrix is uniquely determined by its action on a nonzero vector and its trace, with analytic inverse near the values in question. Hence all first derivatives of \(Y=(r,\nabla r)\) are analytic functions of \(b,Y\) up to the edge from the interior.

For clarity this gives analytic extension by solving the ODE along \(b=\tau v\), \(0\le\tau\le1\), with data \(Y(0)\). For small complex \(v\) the right side is analytic and \(O(|v|)\) with Lipschitz bound \(O(|v|)\) on a fixed small state ball. Picard iteration there converges uniformly to a holomorphic function of \(v\) at \(\tau=1\). For small real \(v\) in an inward cone it agrees with the actual \(Y\) by uniqueness, then with \(r\) in the interior by analytic identity. This proves extension of \(r\), and hence of \(c\), also in the real-center case.

Finally \(e^{i\kappa t}(H+c)\) extends \(U\) across the point and solves the free equation by analytic identity. A real quadrature with nonzero normal derivative then also gives an analytic wall graph. Only the continued derivative was assumed analytic at the outset.

# Proposition 425. Testing every continuation path of the prescribed column by one outgoing derivative

## statement

Fix the actual \(k,d\) and one nonzero realized column \(F\). Let \(U=p+s\) be its total germ at the free end. Put \(\mathcal Q_k=\{\xi\in\mathbb C^3:\xi\cdot\xi=-k^2\}\) and \(\xi_0=ikd\). There are countable sets, depending on this single germ,
\[
 L\subset\{[\eta]\in\mathbb{CP}^2:\eta\cdot\eta=0\},\qquad
 Z\subset\mathcal Q_k\setminus\{\xi_0\},\qquad
 T\subset T_{\xi_0}\mathcal Q_k\setminus\{0\}
\]
with the following properties for a polynomial \(P\) in three variables.

* If the top homogeneous part of \(P\) is nonzero at every member of \(L\), the paths along which \(P(\partial)U\) can be continued are exactly those of \(U\), simultaneously for all complex spatial paths from the free germ.
* If also \(P(\xi_0)=0\), \(P\ne0\) on \(Z\), and \(dP_{\xi_0}(v)\ne0\) for each \(v\in T\), the filtered germs at the same endpoint agree if and only if the original germs differ by a constant multiple of \(p\).

In particular for \(P(\partial)=\partial_n-ik n\cdot d\), only countably many real unoriented axes can be exceptional in the first assertion, simultaneously even for **all nonconstant univariate polynomials** in \(\partial_n\). For the second assertion with this linear \(P\), at most a countable union of great circles and points needs to be excluded. The pattern of the outgoing derivative is \(ik\, n\cdot(\theta-d)F(\theta)\). This is a choice of operation on the given column. There is no exceptional incidence exclusion.

For such a choice of linear filter, for **every pair** realizing \(F\) and every hidden common-fluid component, the two physical total fields agree on that component if and only if their filtered germs there agree. The possibility of a nonzero multiple of \(p\) vanishes in this physical comparison. No agreement on a hidden component is assumed.

## proof

Following the countable chart method of reference 2102, take finite chains of complex open balls with rational real and imaginary center coordinates and positive rational radii, starting about a fixed point of the free germ and with successive nonempty overlaps. A germ fits the chain if it has a holomorphic representative on each ball agreeing on successive overlaps and starting at the germ. Such representatives are unique. Every continuation along a fixed path fits some such chain carrying successive subarcs: subdivide the compact parameter interval inside the representing neighborhoods and use sufficiently small rational balls containing the short subarcs and their endpoints, with agreement at each transition. This uses only openness, compactness and connectedness of intersections of two balls. In particular modifications of the chain after the path is chosen are allowed.

We recall the elementary polynomial facts used here. A proper ideal in a complex polynomial ring in finitely many variables has a common zero. Indeed take a maximal ideal above it. The quotient field has at most countable vector space dimension over \(\mathbb C\); for a transcendental element \(u\) the elements \(1/(u-\lambda)\) for \(\lambda\in\mathbb C\) would be linearly independent by clearing denominators. Thus the field is algebraic over \(\mathbb C\), hence equals it. Moreover a polynomial \(a\) vanishing at every common zero has some power in the ideal: adjoining a variable \(z\) and the equation \(1-za=0\) gives the unit ideal by the first fact. Substitute \(z=1/a\) in a finite expression for one and clear denominators, treating \(a=0\) separately.

For a chain which \(U\) does not fit, the polynomials \(P\) whose images \(P(\partial)U\) do fit form an ideal \(J\) containing \(\xi\cdot\xi+k^2\). The top homogeneous parts of its nonzero members must have a common nonzero zero. Otherwise by the polynomial facts the homogeneous ideal generated by these parts contains a power of each coordinate, so every monomial of some common degree \(N\). Taking homogeneous components in these expressions, for each multiindex \(\alpha\) of degree \(N\) there is \(P_\alpha\in J\) with
\[
                      P_\alpha=\xi^\alpha+\text{terms of degree below }N .
\]
We can take \(N\ge1\). The jet \(Y=(\partial^\beta U)_{|\beta|<N}\) on the starting germ therefore satisfies
\[
                   \partial_jY=C_jY+f_j
\]
with constant matrices \(C_j\), where the entries of \(f_j\) are zero or \(P_\alpha(\partial)U\), known holomorphically along the chain. These equations continue \(Y\) through each full ball. Start at a point of the previous overlap with known jet, and solve along the straight segments to all points of the next ball. The ordinary linear system with holomorphic forcing gives a holomorphic vector there by the matrix exponential and integration. It agrees with the original jet near the starting point, hence on the whole overlap, and all three differential equations and all jet identities hold by analytic identity. The first ball works the same way starting at the base point. This contradicts failure of \(U\) on the chain. Choose one projective common zero for each failing chain; it is null by the Helmholtz symbol. These choices give \(L\). Applying a filter to a continuation always gives a continuation, proving the first equivalence.

For every two chains carrying \(U\) whose final balls intersect, consider the difference \(w\) on this intersection. Omit the cases \(w\in\mathbb C p\). Its annihilator \(I\) in the polynomial ring is proper and contains the Helmholtz polynomial. If it has a common zero other than \(\xi_0\), place one in \(Z\). Otherwise it is contained in the ideal \(\mathfrak m\) of \(\xi_0\), and contains \(\mathfrak m^N\) for some \(N\) by the polynomial facts. The differentials at \(\xi_0\) of its members cannot span all linear functionals. If they did, \(\mathfrak m=I+\mathfrak m^2\) and iteration would give \(\mathfrak m=I\), making \(e^{-ikd\cdot x}w\) constant. Choose a nonzero common annihilating tangent vector for these differentials. It is tangent to \(\mathcal Q_k\) by the differential of the Helmholtz polynomial. Place it in \(T\). There are only countably many chain pairs. The conditions on \(P\) rule out annihilation of each retained difference, whereas \(P(\xi_0)=0\) kills exactly the permitted plane line among the omitted cases.

For a real axial polynomial of positive order (or complex coefficients about a real axis) the highest symbol is a nonzero multiple of \((n\cdot\xi)^j\). The real and imaginary parts of a nonzero null vector are orthogonal of equal nonzero length, so each member of \(L\) forbids only one unoriented axis. Each remaining linear test for the indicated outgoing derivative forbids at most a great circle. Finally actual paths through each own exterior start at the same far germ, using a longer preliminary path on the free end when necessary. At a hidden component the two hard-wall limits both vanish at any simultaneous wall contact, which exists by Proposition 40. If their difference were a multiple of \(p\) on even one open patch there, it would be that multiple throughout the component. The plane has no real zero, forcing the multiple to be zero.

This argument controls what an actual fixed-column differential operation can hide on an arbitrary path. The convex support invariance under polynomial filters in native 54-CA1 does not by itself give these path assertions.
