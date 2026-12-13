# Persistent double contacts force a pair of inverse quadrics

## Statement

For every solid \(H\) considered here, including every competitor, the original sound-soft problem means that \(H\) is a bounded nonempty connected open material with compact connected smooth embedded one-sided complete boundary and connected own exterior \(G_H=\mathbb R^3\setminus\bar H\). Its unique total satisfies
\[
 (\Delta+k^2)U_H=0\quad\text{in }G_H,\qquad
 U_H|_{\partial H}=0\quad\text{from the fluid},\qquad U_H=e^{ikd\cdot x}+s_H ,
\]
where \(s_H\) satisfies the outgoing Sommerfeld condition and \(s_H(R\omega)=e^{ikR}F_H(\omega;d)/(4\pi R)+O(R^{-2})\). Variations of the mathematical experiment use the same boundary and radiation conditions. No joint-fluid connectivity is required.

Fix \(k>0,d\in S^2\) and one original solid \(D\). Let \(B_0\) be a connected regular real zero sheet of its total in the own fluid, meaning a smooth surface patch with nonzero first gradient. Use the physical pair \(U^+,U^-\) from the total and its conjugate, continued from this sheet along targets \(Z\) whose characteristic circles \(\{x\in\mathbb R^3:(Z-x)^2=0\}\) miss the closed solid, with the same continued square-root marking in both fields. Use bilinear complex dot products and squares. The real sheet is analytic by the implicit function theorem on a real component, and belongs to a holomorphic common zero hypersurface locally. Use the irreducible common surface \(\mathcal X\) continued from it.

Suppose on this surface there is a regular open family of two-contact limits. Here are the precise hypotheses for the family.
* The limits form a smooth embedded real three-dimensional patch \(E\) of nonreal targets, arriving on the smooth common graph from the free side. Write \(N=\nabla U^+\) for the limiting gradient. The values and jets to order two of \(U^+\) obey the usual chain rule along \(E\), with the limiting complex derivatives. Assume \(N^2\ne0\) and that \(D^2U^+[w,w]\ne0\) on both nonzero null directions in \(\ker N=N^\perp\) (the nonumbilic test).
* At each target the real circle avoids the open solid and touches its wall at exactly two points \(y_1,y_2\), both strict quadratic minima of the exterior signed distance. For each index write
\[
 Z=y_j+\lambda_j(n_j+i v_j),\quad n_j=\nu_D(y_j),\quad
 v_j\in T_{y_j}\partial D,\quad |v_j|=1,\quad N\cdot(n_j+i v_j)\ne0 .
\]
Here the real normal points out of the material. The projections of \(E\) to the two open frame patches \((y_j,v_j)\) are local diffeomorphisms.

Write \(V_{\mathbb R}=\mathbb R\oplus\mathbb R^3\oplus\mathbb R\) with the form
\[
 \langle (a,x,b),(a',x',b')\rangle=x\cdot x'-ab'-ba',\qquad
                  \mathcal Y(x)=(1,x,x^2/2).
\]
Use the complex bilinear extension. Then there is a **real invertible self-adjoint operator** \(K\) for this form, with associated quadratic form of signature \((3,2)\) up to sign, such that
\[
   \langle K\mathcal Y(x),\mathcal Y(x)\rangle=0\quad (x\in B_0),
   \qquad
   \langle K^{-1}\mathcal Y(y_j),\mathcal Y(y_j)\rangle=0\quad(j=1,2).
\]
The assertion for the two source contacts is on a smaller open subpatch obtainable inside any given open part of the family. The same operator works at both points there. In physical coordinates these equations have degree at most four. In addition each contact projects to a wall region real analytic on an open dense subset. There are open subpatches on which the actual fields extend holomorphically through these two-contact targets on the arriving marking. No algebraic hypothesis on the original sheet or the source patches is made.

This is a local restriction on two-contact families, not a claim about existence of such a family for arbitrary competitors. The geometric proof uses a transport equation for the angular derivative of the contact parameter. We include the equation and its derivation.

## Proof

### 1. The second point determines the angular derivative

Work on a small frame chart for the first contact and suppress its subscript. Use the outward normal \(n\), the shape form \(B\) with \(B(\xi,\eta)=-dn[\xi]\cdot\eta\), and the induced real surface metric. We identify symmetric forms with endomorphisms when acting on tangent vectors. Put
\[
 m=n+iv,\quad Z=y+\lambda m,\quad
 \sigma=\partial_\theta v,\quad \partial_\theta\sigma=-v,\quad
 \kappa=B(\sigma,\sigma),\quad H=B(\sigma,v),\quad
 a=1/\lambda=s+it .
\]
Here \(\theta\) is a real angular variable on tangent unit vectors. The circle has radius \(|\lambda|\) and tangent \(\sigma\) at \(y\). Its arclength acceleration there is \(\Re(\lambda m)/|\lambda|^2\), so
\[
                          A=s-\kappa>0
\]
by the positive second variation. Write \(X=\partial_\theta\) and \(Y\) for the lift of the velocity \(\sigma\) with the frame parallel transported on the wall. Differentiation gives
\[
 Z_X=\lambda_\theta m+i\lambda\sigma,\qquad
 Z_Y=(Y\lambda+i\lambda H)m+(1-\lambda\kappa)\sigma .
\]
These both lie in \(\ker N\), so, setting \(C=N\cdot\sigma/(N\cdot m)\), we obtain
\[
 C=i\lambda_\theta/\lambda,\quad
 Z_X=i\lambda L,\quad Z_Y=(1-\lambda\kappa)L,\quad
 L=\sigma-Cm,\qquad
                    Ya+i(a-\kappa)Xa=iaH.                            \tag{1}
\]
The two real velocities span the complex line \(\mathbb C L\), since \(\Re(a-\kappa)>0\). It is precisely the complex tangent of \(E\), i.e. the intersection of its real tangent space with its multiple by \(i\), by dimension. The other contact has the same complex tangent. Since its two corresponding velocities are perpendicular to \(m_2\), \(L\cdot m_2=0\). Also \(L\cdot m=0\). Thus \(L\) is perpendicular to the real chord \(y_2-y\).

Write \(\lambda=R e^{i\gamma}\). For a real angle \(\xi\) nonzero modulo \(2\pi\), the chord has form
\[
        y_2-y=R\{(1-\cos\xi)\Re(e^{i\gamma}m)+\sin\xi\,\sigma\}.
\]
Since \(m\cdot\Re(e^{i\gamma}m)=e^{-i\gamma}\), it follows that \(C=e^{i\gamma}\cot(\xi/2)\). Now \(Xa=i C/\lambda\) is purely imaginary. Hence \(s=s(y)\) on a product patch, and the real and imaginary parts of (1) give
\[
             A t_\theta-Ht=ds(\sigma),\qquad
                   Yt=t\,t_\theta+sH .                               \tag{2}
\]

### 2. Angular integration and the linear case

Put \(G=sI-B\), so \(A=G(\sigma,\sigma)\) and \(A_\theta=2H\). On an open set where \(G\) is invertible, let \(h=G^{-1}\nabla s\). Then
\[
                     t=h\cdot v+c(y)\sqrt A                          \tag{3}
\]
for a smooth real scalar \(c\), using the positive root in the angular interval. Indeed \(A h_\sigma-H h_v=ds(\sigma)\) with subscripts denoting components, and the integrating factor reduces the homogeneous equation to constancy of \(t/\sqrt A\).

On a patch where \(\det G=0\) identically, \(A>0\) implies constant rank one. Choose a smooth principal frame with \(G=\operatorname{diag}(g,0)\), \(g>0\), \(\sigma=(\cos\theta,\sin\theta),\ v=(\sin\theta,-\cos\theta)\). Then \(A=g\cos^2\theta\). Locally the first equation gives
\[
      t=\frac{s_1}{g}\sin\theta+c_1\cos\theta
                                +\frac{s_2}{2g\cos\theta}
\]
where \(s_j\) are directional derivatives in the two principal directions. This follows by differentiating \(t/\cos\theta\). The second equation of (2) is now a rational identity in sine and cosine. It holds after clearing denominators at all angles by real analyticity in angle alone. The left side has at most a second-order pole at \(\cos\theta=0\), since the connection contributes a smooth angular speed to the lifted directional derivative. The product on the right has a third-order pole if \(s_2\ne0\). Therefore \(s_2=0\) throughout. Again \(t=h\cdot v\) for a smooth real tangent field \(h\).

In fact \(t=h\cdot v\) cannot hold on any open patch. Equations (2) then imply
\[
           \nabla s=Gh,\qquad
             \nabla h=h\otimes h+sB+\mu I                            \tag{4}
\]
with a smooth scalar \(\mu\). For the second identity the difference after removing \(h\otimes h+sB\) has zero value on \((\sigma,v)\) throughout an angular interval, hence at all angles. Any such bilinear form is a multiple of the metric, including the assertion that the skew part vanishes. Thus locally take \(p>0\) with \(\nabla p=-p h\) by closedness. The ambient vector field \(W=\nabla p-sp n\) along the surface has
\[
                             dW=-p\mu\,dy .
\]
Indeed the tangential part is \(\nabla^2p+spB=-p\mu I\), and the normal part is \(B(\cdot,\nabla p)-d(sp)=0\) by the first equation. The coefficient is constant by taking an exterior derivative and using rank two of \(dy\). Thus \(W=b+q y\) with constant real \(b,q\). By its tangential part \(p=P(y)\), with
\[
                    P(Z)=b\cdot Z+q Z^2/2+b_0
\]
for some real constant \(b_0\). It follows that \(P(Z)=p+\lambda W\cdot m=0\) on \(E\), since \(W\cdot m=-pa\), and \(\nabla P(Z)\cdot m=-pa\ne0\).

This contradicts the nonumbilic test. Indeed the complex span of the three-dimensional real tangent of the edge is all of \(T=\ker N\). Since \(P=0\) there, \(\nabla P\) is a nonzero smooth multiple of \(N\). Differentiate that relation along the edge and pair with an arbitrary vector of \(T\). The differentiated multiplier term disappears. By complex span \(D^2P|_{T\times T}\) is the same multiple of \(D^2 U^+|_{T\times T}\), whereas \(D^2P=q I\) vanishes on every null vector as a quadratic form.

We may therefore work on an open dense subset where \(G\) is invertible and \(c\ne0\). These assertions apply to either contact.

### 3. A closed analytic system on the source wall

Let \(l=d\log|c|\). Substitution of (3) into the second equation of (2) gives
\[
\begin{split}
 \nabla s&=Gh,\qquad
 \nabla h=h\otimes h+(s+c^2)B+\mu I,\\
 (\nabla_\sigma B)(\sigma,\sigma)
     &=3ds(\sigma)+2G(\sigma,\sigma)(l(\sigma)-2h_\sigma).
\end{split}                                                         \tag{5}
\]
To check the splitting, the terms without a square root in the second equation of (2) give \(\langle\nabla_\sigma h,v\rangle=h_v h_\sigma+(s+c^2)H\). Multiplying the remaining terms by \(\sqrt A/c\) gives
\[
 A l(\sigma)+\tfrac12\{ds(\sigma)-(\nabla_\sigma B)(\sigma,\sigma)\}
                     = A h_\sigma + h_v H.
\]
Use \(h_v H=A h_\sigma-ds(\sigma)\). The two parts must vanish separately. In a nonscalar principal frame \(\sqrt A\) is not rational on the complexified unit circle, since \(A\) has simple complex zeros there for distinct nonzero eigenvalues of \(G\) (solve for the squared tangent and use that neither component vanishes at a zero). Thus an identity over a real arc cannot equate a nonzero rational function to \(\sqrt A\). In the scalar case \(A>0\) is constant at the given base point and the two displayed parts have opposite parities under \((\sigma,v)\mapsto(-\sigma,-v)\), so again split by trigonometric identity. The multiplier \(\mu\) is defined smoothly as half the trace of the difference in the equation for \(\nabla h\).

We give details of the closure of (5). Work in an orthonormal frame, writing subscripts after a derivative for components and identifying covectors and vectors by the metric. By the Codazzi equation of the Euclidean surface, \(\nabla B\) is fully symmetric. Polarizing the third-order equation yields
\[
 \nabla_k B_{ij}=
   \delta_{ij}s_k+\delta_{ik}s_j+\delta_{jk}s_i+
  \tfrac23\{G_{ij}L_k+G_{ik}L_j+G_{jk}L_i\},\qquad L=l-2h^\flat .      \tag{6}
\]
Here \(h^\flat\) is the corresponding covector. The variables \(s,c,h,B\) now have their full covariant first derivatives as analytic expressions in these variables and \(l,\mu\), with \(dc=c l\). All commutators of covariant derivatives used next are algebraic in the tensor being differentiated and in \(B\) by the curvature commutation formula and Gauss equation. The signs of the curvature terms are immaterial for the linear systems below, which use the actual commutators.

* Antisymmetrize the next derivative in the equation for \(\nabla_i h_j\) in (5). The only undetermined derivatives occur as
\((\nabla_k\mu)\delta_{ij}-(\nabla_i\mu)\delta_{kj}\).
This recovers \(d\mu\) analytically by taking distinct \(i,k\) and \(j=i,k\).
* Put \(D_{ij}=\nabla_i l_j\), a symmetric tensor. Apply \(\nabla_p\) to (6) and subtract the formula with \(p,k\) exchanged. The derivatives of \(ds\) are known by \(\nabla s=Gh\). Apart from the factor \(2/3\), the only undetermined terms are
\[
                G_{ik}D_{pj}+G_{jk}D_{pi}
                      -G_{ip}D_{kj}-G_{jp}D_{ki}.                     \tag{7}
\]
The kernel on symmetric tensors is precisely \(\mathbb R G\). In a diagonal basis with entries \(g_1,g_2\ne0\), take \(k=1,p=2\) and \(ij=11,22,12\), giving the two diagonal tests for \(D_{12}=0\) and \(g_1D_{22}=g_2D_{11}\). Thus
\(D=D^0+\tau G\), with \(D^0\) an analytic expression in the variables already listed and \(\tau\) a smooth scalar. One can take \(D^0\) orthogonal to \(G\) in the metric tensor inner product and solve by a fixed invertible minor locally. This does not require a smoothly diagonalizing frame.
* Commute the derivatives of \(l\) using this formula for \(D\). The derivatives of \(D^0\) are known including the use of \(\tau\) in the derivative of \(l\). The unknown terms are
\((\nabla_p\tau)G_{ij}-(\nabla_i\tau)G_{pj}\).
The two rows of \(G\) are independent, so this determines \(d\tau\) analytically.

These operations show that all first covariant derivatives of \(s,c,h,B,l,\mu,\tau\) are expressed locally by real analytic functions of this list. To see that this gives a real analytic surface without any initial analyticity of coordinates, issue unit-time geodesics from a fixed point with all sufficiently small real initial tangent vectors. Carry the initial orthonormal frame by parallel transport. In that frame the velocity components are the constant initial ones and the displayed systems are ordinary analytic differential equations for the listed quantities. Include the ambient point, frame and normal by the Euclidean moving frame equations \(dy/dt=\dot y,\ d e_i/dt=B(\dot y,e_i)n,\ dn/dt=-B\dot y\), with \(\dot y\) expressed in that frame. The solutions depend analytically on the initial vector by the analytic ordinary differential equation theorem, locally up to time one since the zero-velocity solution is stationary. The exponential parametrization has rank two at zero. This proves real analyticity of the source patch and of all these data in its analytic coordinates.

### 4. Actual extension at simultaneous contacts

Intersect the two open dense frame subpatches from Section 3 on the edge. Each of the two wall points of a target there lies in a real analytic wall patch. By analytic Dirichlet boundary regularity for the constant-coefficient Helmholtz equation with zero data, the physical total extends analytically across both such patches. This implies extension at the complex contact itself as follows.

We recall the source argument to specify the branch. Extend the real scattered field smoothly inside \(D\) with the given exterior jets and coinciding with its local analytic Helmholtz extensions near both contact points. Such an extension is obtained by smooth extension across a compact smooth boundary and cutoff replacements on smaller patches, since the local extensions agree on the fluid. Its negative Helmholtz residual is smooth and supported in the closed material, away from neighborhoods of both points. At the real exterior the total is the plane plus the outgoing volume potential of this residual by radiation uniqueness, and for \(U^-\) use the conjugate density and incoming kernel. Along the free paths the roots of \((Z-x)^2\) for all sources \(x\) continue from the positive ones, giving the physical analytic continuations. At the target in question all squared distances to the compact support are separated from zero. Thus near this target the potentials are holomorphic on the arriving determination. More explicitly choose a sufficiently close arriving point and expand each square root there using a relative change of squared distance less than \(1/2\) on a common ball containing the target. The marking at an interior point fixes the limiting roots at all interior sources by connectedness and continuation along fixed interior paths. This gives the same germ for local arrivals on that marking. Equivalently shrink to a single local side of approach. The limiting field jets agree with the extended jets.

At such a point the holomorphic graph \(M\) of \(U^+=0\) is smooth, and common with the second field on a neighborhood on the graph by analytic identity from the free side. Its complex tangent space at the point is \(T=\ker N\). We will prove a degree bound using this local graph only.

### 5. A family of bounded-degree curves through a fixed point

Fix one target \(P_0\) on this smaller edge, with first source \(y_0\). In analytic wall coordinates and an analytic orthonormal tangent frame, formulas (1) and (3) show that
\[
       Z=y+\frac{n+i v}
                  {s+i h\cdot v+i c\sqrt{G(\sigma,\sigma)}}            \tag{8}
\]
is analytic, with all coefficients now functions of \(y\). It parametrizes points of \(M\) for the nearby real source and real direction parameters. By holomorphic identity the complexification of this formula for all nearby complex parameters takes values in \(M\).

For a fixed complexified \(y\), use the rational half-angle coordinate \(q\) for \(v\) near the given direction (rotating the initial frame as necessary). The components of \(v,\sigma\) in that frame have numerators of degree at most two and denominator \(1+q^2\). Hence \(G(\sigma,\sigma)=D_4(q)/(1+q^2)^2\), with a polynomial of degree at most four nonzero at the base point. The coordinates of \(Z-y\) have quadratic or lower numerators and a common denominator of the form \(D_2(q)+ic\sqrt{D_4(q)}\), nonzero locally. For any ambient polynomial \(F\) of degree at most \(j\) its restriction to this angular curve, after clearing the denominator to power \(j\), consequently has the form
\[
                      P_{2j}(q)+\sqrt{D_4(q)}\,P_{2j-2}(q)
\]
where subscripts give upper bounds on degrees and negative means zero. Any zero of a nonidentically vanishing restriction has order at most \(4j\). Indeed multiply by the expression with negative radical sign. If that product is identically zero, either the original expression vanishes or the radical is rational (unless both coefficients vanish). A rational square root of a polynomial is polynomial here of degree at most two, and the order bound again follows.

Infinitely many of these curves pass through \(P_0\) with different tangent lines. For detail impose \((P_0-y)^2=0\) on the complexification of the wall near \(y_0\). This cuts a smooth complex curve, since the derivative on the real tangent \(v_0\) of the initial frame is \(-2i\lambda_0\ne0\), writing \(\lambda_0\) for the initial generator parameter. Its tangent is spanned by \(\sigma_0\). At each such \(y\), take
\[
    \lambda=(P_0-y)\cdot n(y),\qquad m=(P_0-y)/\lambda=n(y)+i v .
\]
Then \(v\) is a complex unit tangent and gives a nearby complex angle. This \(\lambda\) equals the one in (8) by uniqueness of the intersection on the generator: \(\nabla U^+(P_0)\cdot m_0\ne0\), and both points belong to \(M\). The angular curve is immersed, since its derivative contains \(i\lambda\sigma\) modulo \(m\). Its tangent line at \(P_0\) is \(T\cap (P_0-y)^\perp\), since the points are on the null cone about \(y\), and the two normal equations are independent. The projective restriction of \(P_0-y\) to \(T\) is nonconstant. Its derivative as a covector along the source curve is represented by \(-\sigma_0\), which is not in the span of \(m_0,N(P_0)\). Otherwise dot with \(m_0\) to eliminate the coefficient of \(N(P_0)\), contradicting \(\sigma_0^2=1\). This proves the claim.

### 6. The degree bound

The \(4j\)-jet at \(P_0\) on \(M\) determines the restriction as a germ of any polynomial of degree at most \(j\). In fact if the jet is zero, on each of the angular curves just obtained its order is greater than \(4j\), so the restriction on each is identically zero. A first nonzero homogeneous Taylor term on the smooth complex surface would have to vanish on infinitely many different lines in its tangent plane, an impossibility. Thus the germ on \(M\) vanishes.

The space of restricted polynomial germs therefore has dimension at most \(\binom{4j+2}{2}\), smaller for large \(j\) than the ambient \(\binom{j+3}{3}\). There is a nonzero polynomial vanishing on the graph. Its vanishing ideal is prime by analytic identity, and is generated by one irreducible polynomial \(F_0\). Indeed choose an irreducible vanishing factor; any polynomial not divisible by it cuts it in dimension at most one, which cannot contain a smooth complex surface germ. If \(d_0=\deg F_0\), then for \(j\ge d_0\)
\[
       \binom{j+3}{3}-\binom{j-d_0+3}{3}\le\binom{4j+2}{2}.
\]
Comparison of quadratic leading coefficients gives \(d_0/2\le8\).

Vanishing of the polynomial continues along the irreducible surface \(\mathcal X\) from the open free graph, hence on \(B_0\). Taking a nonzero real or imaginary coefficient part gives a nonzero real polynomial of degree at most sixteen vanishing there. We sharpen this preliminary degree estimate next.

### 7. The degree in the projective quadric

Let \(\mathcal Q\subset\mathbb P^4\) be the projective null quadric of \(\langle\ ,\ \rangle\). Let \(\mathcal M\) be the irreducible projective closure in \(\mathcal Q\) of the lift of \(F_0=0\). The irreducible polynomial \(F_0\) may be scaled to be real: its conjugate vanishes on the real sheet, so also on its local complexification by analytic identity, hence is proportional to \(F_0\) by the dimension argument of Section 6. In the chart with first coordinate one, \(\mathcal Q\) is exactly complex affine three-space with coordinates \(Z\) via \(\mathcal Y(Z)\). We can and do use a smaller patch where the graph \(M\) lies in the smooth locus of \(\mathcal M\). Indeed its singular locus has complex dimension at most one, so cannot contain a real three-dimensional edge. We continue to work where (8) holds with \(c\ne0\) and \(G\) invertible at both contacts.

At a complex source \(y\) near \(y_0\) on the complexified analytic wall patch put \(Y=\mathcal Y(y)\) and
\[
                      V_u=(0,u,y\cdot u).
\]
The angular curve of Section 5 lifts to the hyperplane \(Y^\perp\), with points
\[
               [\,aY+V_m\,],\qquad a=s+i h\cdot v+i c\sqrt A ,
\]
because \(\mathcal Y(y+\lambda m)=Y+\lambda V_m\) for null \(m\). Each hyperplane is the projective tangent hyperplane of \(\mathcal Q\) at \([Y]\). Its section with \(\mathcal Q\) is the quadric cone with points \([\,rY+V_u\,]\), \(u^2=0\). Set \(u_\top=u-(u\cdot n)n\). A second quadratic equation on this hyperplane containing the angular curve is
\[
        (r-s\,u\cdot n-h\cdot u)^2+
             c^2\big((\operatorname{tr}G)(u\cdot n)^2+
                                  G(u_\top,u_\top)\big)=0 .          \tag{9}
\]
Indeed for \(u=m\) the term in parentheses is \(\operatorname{tr}G-G(v,v)=A\). The vertex \([Y]\) does not satisfy (9). Since the cone is irreducible, intersection with (9) is a curve of degree four with multiplicities by Bézout. An irreducible curve \(C_y\) containing the immersed angular arc thus has degree at most four and avoids the vertex. The arc belongs to a single such component by analytic identity, and that component belongs to \(\mathcal M\) since infinitely many points of it do. If \(G\) is scalar throughout a source neighborhood then the chosen square root is constant in angle there, also for nearby complex sources, and the arc satisfies a linear equation in place of (9). Then its component has degree at most two.

We will use the classical resolution theorem for complex algebraic surfaces and the Hodge index theorem on a smooth projective surface (see [Stacks Project, Resolution of Surfaces](https://stacks.math.columbia.edu/download/resolve.pdf), and [McKernan, Theorem 7.15](https://www.math.ucsd.edu/~jmckerna/Teaching/20-21/Spring/206A/l_7.pdf)). Take a smooth projective resolution \(\pi:S\to\mathcal M\) isomorphic over the smooth locus. Write \(H_y\) for the pullback divisor of the hyperplane \(Y^\perp\), with common class \(H\). No such hyperplane contains \(\mathcal M\): that containment would already give an affine equation of the form constant plus linear plus scalar times \(Z^2\) on the common graph, contrary to the nonumbilic test. For this last assertion the gradient of the hyperplane equation in the affine chart can vanish at at most one point unless the equation is constant, so use a neighboring edge point and the final argument of Section 2.

For generic nearby complex \(y\) in the sense of excluding a set of real measure zero in the complex parameter patch, \(H_y\) is smooth and reduced **away from** \(\pi^{-1}([Y])\). To prove this consider the incidence on the product of this complex source patch and \(S\),
\[
                  \langle Y,\pi(p)\rangle=0,\qquad \pi(p)\ne[Y],
\]
using a local nonzero lift of \(\pi(p)\). Its differential in the \(y\)-variables does not vanish. In fact the lift of \(\pi(p)\) equals \(rY+V_u\) with \(u^2=0,\ u\ne0\), and the derivative is \(u\cdot dy\). The complexified source tangent has nonisotropic normal nearby; it cannot be annihilated by nonzero null \(u\). The incidence away from the removed set is a smooth complex manifold. By Sard's theorem its projection to the complex source patch has regular values of full measure. At such values the incidence equation has nonvanishing differential in the \(S\)-variables at every point in question. This proves the assertion and requires no condition at the vertex.

Choose such a \(y\). The strict transform \(\widetilde C_y\) is a component of \(H_y\) of multiplicity one and disjoint from the rest, because it misses the exceptional vertex fiber and meets the smooth locus of \(\mathcal M\) on the original arc. Write \(H_y=\widetilde C_y+D'\). The class \(H\) is nef, being pulled back from a hyperplane. Hence
\[
 \widetilde C_y^2=H\cdot\widetilde C_y=\deg C_y>0,\qquad
                      (D')^2=H\cdot D'\ge0 .
\]
Since \(\widetilde C_y\cdot D'=0\), the Hodge index theorem (one positive direction in the intersection pairing) implies \(D'\) is numerically zero. Consequently
\[
                \deg\mathcal M=H^2=\deg C_y\le4 .                    \tag{10}
\]
This step allows singularities of the algebraic closure, including along curves.

For completeness, \(\mathcal M\) is given on \(\mathcal Q\) by a single real homogeneous equation of degree \(e\) with \(2e=\deg\mathcal M\). Homogenize the irreducible affine equation in the first coordinate. In the graded ring of \(\mathcal Q\) divide out all factors of that first coordinate: they are prime since the section there is the irreducible reduced cone \(x^2=0\). Equivalently whenever the restriction vanishes on that cone the homogeneous polynomial modulo the quadric is divisible by this coordinate. The remaining equation has no component in that section at infinity, and on the affine chart defines the original irreducible reduced surface. Bézout gives the degree formula. The homogeneous representative may be chosen real by the real operations above. The hyperplane case has been excluded. Thus \(e=2\). In particular \(G\) cannot be scalar throughout any source patch by the degree-two version of (10). Shrink on an open dense set so both contacts have nonscalar \(G\).

### 8. The two actual source patches satisfy the inverse equation

Represent the real homogeneous equation by \(P(A,B)=\langle LA,B\rangle\), with \(L\) real self-adjoint in the given bilinear form. Write \(P(A)=P(A,A)\). Adding a scalar multiple of the identity to \(L\) does not change the equation on \(\mathcal Q\). For every real \(y\) on the smaller first patch, the quadratic
\[
                    P(aY+V_m)
\]
vanishes at \(a=s+i h_v+i c\sqrt A\) for an angular interval. Its coefficients are rational in the angular parameter. As in Section 3 the radical is not rational since \(G\) is nonscalar and invertible. Hence the other root with the opposite radical sign also gives zero identically. The polynomial cannot be identically zero in \(a\) for all these directions. Otherwise the whole quadric cone at \(Y\) would lie on \(\mathcal M\), first by rational continuation in the null directions, then by closure. This contradicts irreducibility and (10) with degree four. In particular \(P(Y)\ne0\), and comparison gives
\[
  P(Y,V_m)=-P(Y)(s+i h_v),\qquad
  P\big(V_m+(s+i h_v)Y\big)=P(Y)c^2 A.                               \tag{11}
\]
Put \(U=V_n+sY\), \(W_\xi=V_\xi+h_\xi Y\) for tangential \(\xi\). These letters are local vectors in the lift. We have
\[
 \langle U,U\rangle=1,\quad
 \langle U,Y\rangle=\langle U,W_\xi\rangle=0,\quad
 P(Y,U)=P(Y,W_\xi)=0,\quad P(U,W_\xi)=0 .
\]
The last assertion follows by taking imaginary parts of the second equation in (11) on real angles and using linearity. The four vectors \(Y,U,W_{\xi_1},W_{\xi_2}\) for a tangent basis span \(Y^\perp\). Thus
\[
                     LU=t_0 U+bY,\qquad t_0=P(U).
\]
The number \(t_0\) is constant locally: \(dU[\xi]=V_{G\xi}+ds(\xi)Y=W_{G\xi}\) (the derivative of \(y\cdot n\) uses \(\xi\cdot n=0\)), so \(P(U,dU)=0\). Differentiating the vector equation and pairing with \(W_\eta\) yields
\[
            P(W_\zeta,W_\eta)=t_0\,\zeta\cdot\eta+
                                       b\,G^{-1}(\zeta,\eta)
\]
after putting \(\zeta=G\xi\). Now (11) gives
\(-bG^{-1}(v,v)=P(Y)c^2 A\).
Since \(G^{-1}(v,v)=A/\det G\), one has \(b=-P(Y)c^2\det G\ne0\).

The operator \(K=L-t_0 I\) is invertible. Any nonzero real kernel vector would be perpendicular to every \(Y\) in the source patch by \(KU=bY\) and self-adjointness. This would put the source patch on a real plane or sphere, since the lifted linear equation has exactly the constant, linear and scalar quadratic terms in real coordinates (a nontrivial constant or a point locus cannot contain the patch). Then \(G\) would be scalar. Thus \(K\) has no kernel and
\[
                         \langle K^{-1}Y,Y\rangle=0
\]
by \(\langle U,Y\rangle=0\).

The second contact gives exactly the same shift. Indeed \(\mathcal Z=\mathcal Y(Z)=Y+\lambda V_m\) satisfies \(P(\mathcal Z)=0\), and the lifted \(U\) is \(\Re(\mathcal Z/\lambda)\). The real and imaginary parts of \(\mathcal Z\) are orthogonal of equal strictly positive squared length for \(\langle\, ,\,\rangle\) (the imaginary part has first coordinate zero and spatial part \(\Im Z\ne0\)). On their real plane \(P\) is a scalar multiple of this metric by \(P(\mathcal Z)=0\); evaluation on \(U\) gives that scalar. This works at both contacts. Therefore the two shifts agree, and \(\langle K\cdot,\cdot\rangle\) vanishes identically on a real two-plane. Its nondegeneracy in dimension five gives signature \((3,2)\) up to sign. Finally the real missed sheet lies in the affine part of \(\mathcal M\), so satisfies the asserted first equation. This proves the result.

