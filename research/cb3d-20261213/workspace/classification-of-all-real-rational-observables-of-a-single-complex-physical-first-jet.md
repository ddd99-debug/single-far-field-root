# The real subfield of a single physical complex first jet

## Statement

For every solid \(H\) considered here, including every competitor, the original sound-soft problem means that \(H\) is a bounded nonempty connected open material with compact connected smooth embedded one-sided complete boundary and connected own exterior \(G_H=\mathbb R^3\setminus\bar H\). Its unique total satisfies
\[
 (\Delta+k^2)U_H=0\quad\text{in }G_H,\qquad
 U_H|_{\partial H}=0\quad\text{from the fluid},\qquad U_H=e^{ikd\cdot x}+s_H ,
\]
where \(s_H\) satisfies the outgoing Sommerfeld condition and \(s_H(R\omega)=e^{ikR}F_H(\omega;d)/(4\pi R)+O(R^{-2})\). Variations of the mathematical experiment use the same boundary and radiation conditions. No joint-fluid connectivity is required.

Fix \(k>0\) and a unit vector \(d\). Take any one such body. Write \(U=U_H,\ s=s_H,\ F=F_H\) and fix real orthonormal coordinates with \(d=e_3\). All rational functions below have complex constant coefficients. Their inputs are the complex variables themselves, with no conjugates allowed in a formula. Being real is a property of the evaluated formula on a nonempty open set in the true exterior where the denominator is nonzero.

The four functions \(U,\partial_1 U,\partial_2 U,\partial_3 U\) are algebraically independent over \(\mathbb C\). The rational functions of them that are real in the above sense form precisely

* \(\mathbb R\) if the material is not a body of revolution about a line parallel to \(d\),
* \(\mathbb R(\partial_1 U/\partial_2 U)\) if it is such a body of revolution.

In the latter case the generator is \((x_1-o_1)/(x_2-o_2)\), wherever defined, with \(o\) on the axis. The proof also gives the following local-to-global rule. Every polynomial relation in any finite derivatives (including order zero) of \(U,\bar U\), with polynomial coefficients in \(x\), valid on a nonempty open fluid set, holds throughout the own exterior under all the substitutions
\[
       U\longmapsto z p+w s,\qquad
       \bar U\longmapsto z^{-1}\bar p+w^{-1}\bar s,\qquad
       p=e^{ikd\cdot x},\qquad z,w\in\mathbb C^*.
\]

## Proof

### Separating the plane and the spherical wave

All given relations continue throughout the connected exterior by real analyticity. At infinity the physical Green representation by compact wall data gives
\[
 s(r\theta)=\frac{e^{ikr}}r h(t,\theta),\qquad
 t=\frac1{ikr},\qquad h(0,\theta)=\frac{F(\theta)}{4\pi}.
\]
The function \(h\) is analytic at \(t=0\), also in local real analytic angular coordinates. Indeed in the outgoing kernel expand \((1-2\theta\cdot y/r+y\cdot y/r^2)^{1/2}\) at 1 for bounded source points \(y\), removing the phase \(e^{ikr}\) before expanding the exponential. The same form holds for every fixed finite Cartesian derivative. Also \(F\) extends holomorphically to the whole complex quadric \(\theta\cdot\theta=1\) with growth \(C\exp(C|\theta|)\) by the compact wall Fourier integral. We use \(F(d)\ne0\), from the sound-soft optical theorem \(\Im F(d)=k\int_{S^2}|F|^2/(16\pi^2)\) in this normalization and Rellich uniqueness, since \(p\) cannot vanish on the wall.

Fix \(\theta\) with \(d\cdot\theta\) irrational. Upon expansion a polynomial relation is a finite sum of modes
\(e^{ikr(m d\cdot\theta+n)}\)
with integer pairs \((m,n)\) and coefficients meromorphic at \(1/r=0\). All coefficients must vanish. Otherwise take the lowest Laurent order among the nonzero coefficients and divide by this power of \(1/r\). The trigonometric sum of the leading constants would tend to zero, incompatible with its positive limiting mean square on long intervals since the frequencies are distinct. Thus inserting \(z^m w^n\) into each summand preserves the identity on the end, also for all directions by continuity (the expansions converge on a common end), and then throughout the fluid. This proves the substitution rule.

### Reduction to two projective variables

Use the invertible linear change of the formal first jet to
\[
 A=U,\qquad B=\nabla U-ikdU=V,\qquad V=\nabla s-ikd s.
\]
The substitution allows \((A,B)=(a+w s,w V)\) with \(a=zp\) and \(w\) independently arbitrary nonzero. A holomorphic polynomial identity would thus make each coefficient in \(A\) and each homogeneous piece in \(B\) of that coefficient vanish on \(V(x)\). On every direction with \(F\ne0\),
\[
 W:=V/s\longrightarrow \eta=ik(\theta-d).
\]
The real directions of \(\theta-d\) fill an open subset of the projective plane as \(\theta\) varies over any nonempty open patch away from \(d\). Consequently no nonzero homogeneous polynomial can vanish on these limit vectors. This proves algebraic independence.

Now let a nonzero formal rational function \(P(A,B)\) be real after physical evaluation on an open set. Apply the rule to the cleared identity with its conjugate. For \(|a|=|w|=1\) the values
\[
                         P(a+w s,w V)
\]
are real whenever defined. Expand the numerator and denominator in homogeneous degrees of \(B\), treating \(A\) as a parameter. Invert \(P\) if needed so the lowest numerator degree is at least the lowest denominator degree. For \(a\) on a small open unit arc and \(\theta\) in a small open patch we may assume both leading pieces evaluated at \((a,\eta)\) and \(F(\theta)\) are uniformly away from zero, by the open set of projective directions just noted and by shrinking. Take \(r\) sufficiently large. Writing \(\lambda=w s\), after dividing each polynomial at \((a+\lambda,\lambda W)\) by its corresponding lowest power of \(\lambda\), its remaining factor stays nonzero for \(|w|\le1\), by uniform convergence. Hence the quotient has a removable singularity at zero and is holomorphic on a neighborhood of the closed disk. It is real on the circle and thus constant. The two orders are equal, since unequal orders would give constant zero despite the nonvanishing on the circle.

Write the formal expansion
\[
              P(a,\lambda B)=P_0(a,B)+\lambda P_1(a,B)+\cdots
\]
with the coefficients homogeneous of degrees 0 and 1 respectively for the displayed terms. Constancy gives
\[
 P(a+\lambda,\lambda W)=P_0(a,W),\qquad
                 \partial_a P_0(a,W)+P_1(a,W)=0 .
\]
The first equality is an identity in \(\lambda\). Taking the limit \(W\to\eta\) in the second gives the formal rational identity
\[
 P_1(a,B)=-L(B)\partial_a P_0(a,B),\qquad
 L(B)=-\frac{B\cdot B}{2ik\,d\cdot B}
\]
by homogeneity, since \(L(\eta)=1\), the dot is bilinear, and identities on the arc extend in \(a\). But \(L(W)\ne1\) for all large \(r\) on this patch. Indeed
\[
 W\cdot W+2ik d\cdot W
       =(\nabla s/s)\cdot(\nabla s/s)+k^2
       =-2ik/r+O(r^{-2}),
\]
using the tangential nature of the first angular correction. Thus \(\partial_aP_0(a,W)=0\). Passing again to the limit gives \(\partial_aP_0=0\) identically. In the first equality now take \(W\to\eta\) after clearing denominators, with \(\lambda\) free. Varying \(a\) on the arc and \(\lambda\ne0\) gives \(P(A,B)=P_0(B)\) identically, again by the projective open set. The conclusion is unchanged on undoing any inversion. Moreover \(P_0\) is real on an open set of real directions by taking the limit of its real values at \(W\). In the affine chart it can therefore be expressed over \(\mathbb R\) (average the rational expression and its coefficient conjugate).

Suppose from now on it is nonconstant. Write \(P_0(B)=f(-B_\perp/B_3)\) with \(f\in\mathbb R(y_1,y_2)\). The pair \(-V_\perp/V_3\) can also be computed using
\[
 T=\frac{V}{ik s}
 =\theta-d+t(-\theta+\nabla_S\log h_0)
       +t^2(-b\theta+\nabla_S b)+O(t^3),
 \qquad h_0=h(0,\cdot),\qquad b=h_t(0,\cdot)/h_0 .
\]
Here \(\nabla_S\) is the spherical gradient. This follows by radial and angular differentiation. Local logarithms are used only where \(h_0\ne0\). Reality after clearing denominators holds everywhere the expression is defined.

### Two consequences of reality at infinity

For fixed real \(\theta\ne d\), set
\[
 y=\frac{\theta_\perp}{1-\theta_3},\quad
 Q=1+y\cdot y,\quad
 \theta(y)=\left(\frac{2y}{Q},1-\frac2Q\right),\quad
 I(y)=\frac{4}{Q^2}F(\theta(y))F^\#(\theta(y)),\quad
 F^\#(\theta)=\overline{F(\bar\theta)} .
\]
Then
\[
                          \nabla f\cdot\nabla I=0.                 \tag{1}
\]
Indeed the coefficient of the purely imaginary \(t\) in \(P_0(T)\) must have zero real part. With \(C=\nabla P_0(\theta-d)\) this means
\(C\cdot(\nabla_S\log|F|-\theta)=0\).
The tangent projection of \(C\) is \(\nabla_S(f\circ y)\), and by \(C\cdot(\theta-d)=0\) its product with \(\nabla_S\theta_3\) is \((1-\theta_3)C\cdot\theta\). This gives orthogonality to the spherical gradient of \(\log((1-\theta_3)|F|)\). Stereographic coordinates are conformal, proving (1) first at regular points and then as an analytic identity with denominators cleared.

For the second consequence translate the body transversely so that \(a=\nabla_S\log h_0(d)\), viewed as a two-vector, is real. The translation law multiplies the amplitude by \(e^{ik(d-\theta)\cdot o}\) for a real shift \(o\), and \(P_0(V)\) is unchanged at corresponding points. Put \(L_0=\operatorname{Hess}_S\log h_0(d)\), \(b_0=b(d)\), \(b'=\nabla_S b(d)\). In the graph coordinates \(\theta=(u,\sqrt{1-u\cdot u})\) near \(d\), take \(u=t v\). For real \(r\) and purely imaginary two-vector \(v\), this is a real direction. Directly,
\[
 \begin{split}
 T_\perp &= t(v+a)+t^2(-v+L_0 v+b')+O(t^3),\\
 -T_3 &= t+t^2(v\cdot v/2+a\cdot v+b_0)+O(t^3),\\
 -T_\perp/T_3 &=a+v+t E(v)+O(t^2),\\
 E(v)&=-v+L_0 v+b'-(v+a)(v\cdot v/2+a\cdot v+b_0).
 \end{split}
\]
Indeed the normal component of the spherical gradient in the third direction is \(-t a\cdot v+O(t^2)\), and the graph chart has vanishing Christoffel symbols at zero. Conjugation sends \(t,v\) to \(-t,-v\) on this slice. Comparing constant terms of the real rational observable and then first-order terms gives, as rational identities,
\[
 f(a+v)=f(a-v),\qquad
 \nabla f(a+v)\cdot(E(v)-\bar E(-v))=0
\]
where the bar on \(E\) conjugates coefficients only. The second uses the differentiated first identity. The purely imaginary slice suffices by polynomial continuation after clearing. Taking real coefficients gives
\[
 \nabla f(a+v)\cdot X(v)=0,\qquad
 X(v)=M v-(v\cdot v)v/2,\qquad
 M=\Re L_0-(1+\Re b_0)\operatorname{Id}-aa^{\mathsf T}.            \tag{2}
\]
In particular \(M\) is real symmetric.

### The conic and the center

By (1) and (2), \(\nabla I(y)\) and \(X(y-a)\) are parallel on the real plane, first generically since \(f\) is nonconstant, then everywhere by analyticity. The same holds for \(\nabla[I(2a-y)]\), since \(X\) is odd. We claim
\[
                             I(2a-y)=I(y).                       \tag{3}
\]
Indeed on all sufficiently distant rays from \(a\), \(I(a+\rho e)=4|F(d)|^2\rho^{-4}(1+O(1/\rho))\) uniformly with differentiated expansion, so its radial derivative is strictly negative. Each sufficiently small positive level there is a single connected polar graph, and the reflected function is constant along it by parallelism (the cubic term precludes distant zeros of \(X\)). Thus \(I(2a-y)=g(I(y))\) there for a strictly increasing function \(g\), as is seen along any fixed ray. Reflection twice yields \(g(g(c))=c\) for all small enough \(c>0\), as \(g(c)\to0\). Strict increase forces equality with \(c\), proving (3) by continuation.

The function \(I\) is holomorphic on \(\mathbb C^2\setminus\{Q=0\}\). It cannot extend holomorphically across a relatively open part of that conic. To see this, removability near one point propagates along the connected smooth conic by expanding in the transverse coordinate \(Q\) on small product charts. All negative Laurent coefficients are holomorphic in the other variable and propagate zero across overlapping charts. But if the whole conic were removable, restriction to \(y=\zeta e\) for any fixed real unit two-vector \(e\) would give an entire function of \(\zeta\) decaying at complex infinity, since \(\theta(\zeta e)\to d\). This contradicts the nonzero real tail. If \(a\ne0\), (3) extends by holomorphic uniqueness in the connected complement of the two distinct conics \(Q(y)=0,\ Q(2a-y)=0\) and supplies such a continuation away from their intersections. Hence \(a=0\).

Let \(J\) denote planar rotation through \(\pi/2\). The polynomial field \(JX\) annihilates \(I\) on its holomorphic domain. It must be tangent to the conic at every point. Otherwise a local holomorphic flow chart with initial transversal the conic would make \(I\) independent of the flow coordinate on a punctured product, again extending it. Thus \(y\cdot J M y=0\) on \(Q=0\). Evaluating at \(y=i e\) for every real unit \(e\) gives \(M\) scalar. By (2) it follows that \(y\cdot\nabla f=0\), hence \(f\in\mathbb R(y_1/y_2)\) by writing the rational function in \(y_1/y_2,y_2\) and differentiating in the second variable. Parallelism of \(\nabla I\) and \(X\) now makes \(I\) radial. In particular \(|F|^2\) is independent of azimuth about \(d\).

### From intensity to the physical wall

We give the axial special case of the finite azimuthal intensity argument in full. Use \(u=\theta_1+i\theta_2,\ v=\theta_1-i\theta_2,\ z=\theta_3,\ uv=B(z)=1-z^2\). In the chart \(u\ne0\), \(FF^\#=H(z)\) for an entire function \(H\), by holomorphic continuation from real latitudes (or by differentiating in azimuth). On the connected base \(\{z:B(z)H(z)\ne0\}\) each fiber function \(F(u,B(z)/u,z)\) is zero-free on \(\mathbb C^*\). Its winding on circles about zero is zero, as this integer is locally constant and vanishes for real latitudes near \(d\) by \(F(d)\ne0\). Thus on each such fiber \(F=e^{g(u)}\) with holomorphic logarithm. The exponential bound for \(F,F^\#\) and their constant nonzero product on the fiber give
\[
 |\Re g(u)|\le C (|u|+|B(z)|/|u|)+C_z
\]
with \(C\) independent of \(z\). Taking Fourier coefficients on circles of radius \(\rho\), those at \(n>0\) are \((g_n\rho^n+\bar g_{-n}\rho^{-n})/2\) for the Laurent coefficients of \(g\). Letting \(\rho\to\infty,0\) leaves only orders \(0,\pm1\) and gives uniform bounds for \(g_1\) and \(g_{-1}/B(z)\). They are single-valued holomorphic in the base by contour extraction from \(u F_u/F\) in this chart. Boundedness removes all isolated exceptions, so both are constants \(c,h_*\) by Liouville. On a good real latitude the modulus is constant, giving \(h_*=-\bar c\). Thus the azimuthal dependence comes only from
\(\exp(cu-\bar c v)\), a pure transverse translation phase on the real sphere. The transverse gradient of \(\log h_0\) at \(d\) is already zero, so \(c=0\) (the remaining factor is constant on each latitude, and the linear phase has a nonzero transverse derivative unless \(c=0\)). Thus in the chosen translated coordinates the complex amplitude is axial.

Rotation invariance of the scattered wave on the end follows by Rellich, and the angular derivative of \(U\) vanishes in the entire own exterior by analyticity. At any wall point where the rotation field were transverse, it would remain transverse on a patch. There the Dirichlet trace and vanishing rotation derivative imply zero Neumann trace, impossible by boundary Cauchy uniqueness (extension by zero across the patch and interior uniqueness). The rotation field is therefore tangent everywhere, and its flow preserves the complete compact boundary and the unbounded component of its complement, hence the material. Conversely a body of revolution around a line parallel to \(d\) has invariant total wave by forward uniqueness. The derivative ratio in the statement follows by differentiating along the rotation generator. Algebraic independence prevents a nonzero denominator polynomial from vanishing on an open set. Since \(y_1/y_2\) on the projective jet equals \(\partial_1 U/\partial_2 U\), this proves both field claims.

The argument classifies an extra reality condition. A second zero surface by itself has not been shown to imply any such condition on an open fluid set.

