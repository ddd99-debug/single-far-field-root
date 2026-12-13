# Analytic walls determined by every single plane via division in the three-dimensional Lie ball

## Statement

For every solid \(H\) considered here, including every competitor, the original sound-soft problem means that \(H\) is a bounded nonempty connected open material with compact connected smooth embedded one-sided complete boundary and connected own exterior \(G_H=\mathbb R^3\setminus\bar H\). Its unique total satisfies
\[
 (\Delta+k^2)U_H=0\quad\text{in }G_H,\qquad
 U_H|_{\partial H}=0\quad\text{from the fluid},\qquad U_H=e^{ikd\cdot x}+s_H ,
\]
where \(s_H\) satisfies the outgoing Sommerfeld condition and \(s_H(R\omega)=e^{ikR}F_H(\omega;d)/(4\pi R)+O(R^{-2})\). Variations of the mathematical experiment use the same boundary and radiation conditions. No joint-fluid connectivity is required.

Use any real center as the origin, \(R>0\), and
\[
 Q(z)=z\cdot z,\qquad
 L(z)=\big(|z|^2+2|\Re z\times\Im z|\big)^{1/2},\qquad
                  \mathbb B=\{z\in\mathbb C^3:L(z)<1\}.
\]
Squares denoted by \(Q\) are bilinear; \(|z|\) is the Hermitian length. Let \(f\) be holomorphic on \(\mathbb B\), smooth to its closure (all complex derivatives have continuous limits), with
\[
 f(\bar z)=\overline{f(z)},\qquad f(0)>0,\qquad
             0<\min_{\overline{\mathbb B}}|f|
                     \le\max_{\overline{\mathbb B}}|f|=b_*<1 .        \tag{1}
\]
For a real oriented plane through the origin with oriented orthonormal basis \(e_1,e_2\), write on its complexification
\[
            \xi=z_1+i z_2,\qquad \eta=z_1-i z_2 .
\]
Here \(\mathbb B\) cuts out \(|\xi|,|\eta|<1\), and \(Q=\xi\eta\). For \(b_*<|\xi|\le1\) let \(\eta=F_E(\xi)\) be the unique root in \(|\eta|<1\) of
\[
                               Q(z)=f(z).                             \tag{2}
\]
Require that for a dense set of oriented real planes \(E\) this function has no holomorphic continuation through any nonempty open arc of \(|\xi|=1\). This condition is independent of the choice of oriented basis. It is purely geometric. We give explicit examples below.

For each real unit \(\omega\) let \(t(\omega)\) be the unique positive solution in \(0<t<1\) of \(t^2=f(t\omega)\). Form the reference \(H\) with real radial wall
\[
                         x=\frac{R}{t(\omega)}\,\omega .               \tag{3}
\]
This is a real analytic original solid. **For every** \(k>0,d\in S^2\), its complete complex column for the single prescribed incident plane determines it among all original solids. More precisely the actual total has a single real continuation to \(|x|>R\), smooth to the sphere, with no real Helmholtz continuation across any point of the sphere. Every relatively open smooth real zero surface in \(|x|>R\) is contained in (3). The hypotheses of the theorem permit fully three-dimensional angular dependence. They have not been obtained for arbitrary smooth obstacles.

## Proof

Our variables in (1)–(3) are inverted coordinates. In physical space the complex point is \(Z\), with
\[
          z=R Z/Q(Z),\qquad Z=R z/Q(z),\qquad Q(z)=R^2/Q(Z).
\]
The elementary geometry and ordinary-contact lemma in Appendix B are in physical coordinates. The analytic two-root theorem needed there is proved in Appendix A with its own notation.

### 1. The analytic walls and their plane graphs

On a complexified real center plane the formula \(L=\max(|\xi|,|\eta|)\) follows by squaring. Every complex point belongs to such a plane. In particular the domain is balanced and star shaped. Another useful formula is
\[
                 L(z)=\max_{n,v}|(n+i v)\cdot z|
\]
over real orthonormal pairs: the squared modulus for each pair is bounded by the sum of the squared lengths of the two real parts of \(z\) (real and imaginary) plus twice the area of their parallelogram, with equality by orienting a plane containing both vectors. Thus \(L\) is a norm. On \(|\xi|,|\eta|<1\) with \(|\xi|>b_*\), the function \(\xi\eta-f(z)\) has one simple zero in the second disk by Rouché, taking a circle of radius strictly between \(b_*/|\xi|\) and one. This also works on the closed first edge by uniform limiting holomorphy in the second variable. Thus \(F_E\) exists, is smooth up to the edge and is holomorphic inside the annular range. A basis rotation only multiplies each coordinate by a constant phase.

On the radial disk \(z=t\omega\) the same argument gives two zeros counting multiplicity of \(t^2-f(t\omega)\) in \(|t|<1\). There is one real positive and one real negative zero by (1) and continuity. Both are simple. This proves (3), with analytic regularity by the implicit function theorem and compactness of the real unit sphere. The bounded open radial interior is connected, its whole boundary is a connected embedded one-sided sphere, its exterior connected. The closed ball of radius \(R\) is strictly inside.

For every plane \(E\) the reduced complex curve (2) in the bidisk is irreducible and contains its real oval \(\eta=\bar\xi\). In fact the oval is connected, consists of regular points by the radial derivative, and belongs to one irreducible component. That component is invariant under \((\xi,\eta)\mapsto(\bar\eta,\bar\xi)\). Each component must meet at least one collar \(|\xi|>b_*\) or \(|\eta|>b_*\), since otherwise it is compact inside the bidisk, impossible by the maximum principle. Thus the invariant component meets both. On each collar the curve is a single simple connected graph by the preceding argument. Each can therefore belong only to this component, which proves the assertion. The graph stays off \(Q=0\) by (1).

### 2. A division problem with an outgoing-wave correction

We give the construction in detail. It is important to obtain the continuation to the entire sphere of radius \(R\) from the **physical** Dirichlet condition on (3). An arbitrary analytic collar would not supply this depth of continuation.

Use the Hilbert space \(\mathcal A\) of holomorphic polynomial limits in the \(L^2\) norm on \(z=e^{i\sigma}\omega\), with product probability measure in \(\sigma\) and real unit \(\omega\). We describe its elementary properties. Write \(\mathcal H_l\) for homogeneous harmonic polynomials of degree \(l\) with the ordinary unit sphere norm. Then
\[
              \mathcal A=\bigoplus_{j,l\ge0} Q^j\mathcal H_l,\qquad
                  \mathcal H=\bigoplus_{l\ge0}\mathcal H_l .
\]
For polynomials use the harmonic decomposition of homogeneous polynomials, obtained successively by subtracting multiples of \(Q\) to kill the Laplacian. For example \(\Delta(Q^j H_l)=2j(2l+2j+1)Q^{j-1}H_l\) proves the decomposition inductively. Orthogonality follows by the phase Fourier degree \(2j+l\) and the sphere degrees. Each polynomial has sup norm on the closed ball equal to the supremum on these rotated spheres: restrict to any real plane bidisk and use the two-variable maximum principle, since the distinguished two-torus consists precisely of rotated real directions in that plane. On the sphere a degree \(l\) harmonic has supremum at most \(\sqrt{2l+1}\) times its norm by the addition formula. Homogeneity and Cauchy–Schwarz now give locally normally convergent holomorphic series in \(\mathbb B\) for all members of \(\mathcal A\), with continuous point evaluations, and unique coefficients by Taylor expansion. Every holomorphic function continuous up to the ball belongs to \(\mathcal A\) and multiplies it boundedly by its supremum norm: first dilate by real factors tending to one, using uniform convergence on the closure, and approximate each dilation uniformly by its homogeneous series by Cauchy in the dilation variable.

Multiplication \(S\) by \(Q\) is isometric, its orthogonal complement of the range is \(\mathcal H\). The bounded map
\[
        (H,B)\in\mathcal H\oplus\mathcal A
                       \longmapsto H+(Q-f)B\in\mathcal A              \tag{4}
\]
is invertible. Indeed apply \(S^*\) to solve for \(B\) by \(I-S^*M_f\), invertible since \(\|M_f\|\le b_*<1\), then the remainder uniquely gives \(H\). Multiplication is denoted by \(M\).

Let \(g=\sqrt f\) holomorphic on the ball with \(g(0)>0\); it is smooth and nonvanishing on the closure by (1), for example by integrating the logarithmic derivative on radial segments. It is real positive on the real ball. Put
\[
  c_l=-i(2l-1)!!(kR)^{-l-1},\qquad
  A_l(s)=\frac{h_l^{(1)}(kR/s)}{c_l s^{l+1}},\qquad (-1)!!=1 ,
\]
where \(h_l^{(1)}\) is the outgoing spherical Hankel function. Uniformly on compact subsets of \(s\ne0\),
\[
                          A_l(s)=1+O((l+1)^{-1})                     \tag{5}
\]
with the same order for fixed derivatives of the difference. For verification set \(x=kR/s\). The finite formula
\[
 h_l^{(1)}(x)=(-i)^{l+1}\frac{e^{ix}}x
      \sum_{j=0}^{l}\frac{i^j(l+j)!}{j!(l-j)!(2x)^j}
\]
follows from the spherical Hankel recurrence. Dividing by its singular leading monomial and reversing the sum gives
\[
     e^{ix}\sum_{a=0}^{l}\frac{(-i x)^a}{a!}
                 \prod_{h=0}^{a-1}\frac{2(l-h)}{2l-h}.
\]
For \(l>0\) the product lies in \([0,1]\) and differs from one by at most \(a^2/l\), by summing the individual deficits. The exponential tail gives (5), and Cauchy yields the derivative statement. The displayed sum also gives bounded ratios for all real \(|x|\le kR\).

We solve the equation for \(H=\sum H_l\) and \(B\),
\[
       \sum_{l\ge0} A_l(g(z))H_l(z)+(Q-f)B
                =-\frac{\exp(ikR\, d\cdot z/f(z))}{g(z)}.             \tag{6}
\]
The left operator is a compact perturbation of (4). For the tail of the correction use (5) and
\(\sum_{l\ge m}(1+l)^{-1}\|H_l\|\le
(\sum_{l\ge m}(1+l)^{-2})^{1/2}\|H\|\);
each truncated sum has finite rank. Thus it suffices to show injectivity. Given an element of the kernel form the field
\[
            s(\rho\omega)=\sum_{l\ge0}
                    c_l^{-1}h_l^{(1)}(k\rho) H_l(\omega),
                         \qquad \rho>R .                              \tag{7}
\]
It is an outgoing Helmholtz solution there. On each compact exterior annulus this follows with all derivatives by the geometric factor \((R/\rho)^{l+1}\) in (5) and the polynomial spherical harmonic derivative estimates (or local elliptic estimates on partial sums). To see radiation, fix a sphere \(\rho_0>R\) and take the unique radiating solution with the indicated smooth Dirichlet trace there. Separation into the orthogonal spherical harmonics, with nonzero Hankel denominators by the Wronskian, gives exactly (7) outside that sphere. This proves the assertion for arbitrary square-summable input.

On (3) we have \(z=t\omega,\ g(z)=t,\ \rho=R/t\). Hence (7) equals \(g(z)\sum_l A_l(g(z))H_l(z)\), zero by the homogeneous equation. Exterior Dirichlet uniqueness gives \(s=0\) outside (3), so each \(H_l=0\) by harmonic projection sufficiently far away. Then \(B=0\) by (4). The Fredholm alternative now gives a unique solution of (6) for the displayed holomorphic right side. For this solution (7) is precisely the physical scattered field by its trace and radiation. Since the center and physical phase are arbitrary, this argument applies separately to every prescribed \(k,d\).

The solution has rapidly decreasing degree norms. Indeed replace \(z\) by \(e^{i\sigma}z\) in the coefficients and the right side of (6), including the factor \(Q\) which becomes \(e^{2i\sigma}Q\). The resulting family of operators and right sides is smooth in norm. For the compact correction this follows for each derivative by (5), smoothness of \(g\) and the same square summation; the remaining terms use the uniform multiplication bound. The family is invertible by conjugation with the phase action, which is unitary and preserves \(\mathcal H\). Smooth inversion implies that \(H(e^{i\sigma}\cdot), B(e^{i\sigma}\cdot)\) are smooth Hilbert-valued functions. By phase Fourier coefficients \(\|H_l\|=O_M((1+l)^{-M})\) for every \(M\). Thus (7) is smooth up to the real sphere by (5), the radial powers, and polynomial bounds for all fixed sphere derivatives. Those bounds follow also by restricting to great circles and applying the trigonometric Bernstein inequalities to rotations.


### 3. Continuation on the whole graph

For the rest of the proof use the spherical two-lift representation of Appendix B for the field just constructed. If the marked central root is \(\rho\), then
\[
   \rho^2=Q(Z),\qquad s_0=R/\rho,\qquad s_0^2=Q(z),\qquad
   \mathcal U^+(Z)= e^{ik d\cdot Z}
                  +s_0\sum_l A_l(s_0)H_l(z).                          \tag{8}
\]
Indeed the spherical domain becomes \(z\in\mathbb B,\ Q(z)\ne0\) since in its real center plane
\[
               u=Z_1+iZ_2,\quad w=Z_1-iZ_2,\qquad
                     \xi=R/w,\quad\eta=R/u .
\]
Thus (8) converges locally normally there by (5) and the polynomial bounds, and agrees on the physical real end by (7). The lifts are connected by Appendix B. At every point of (2) on the marking \(s_0=g(z)\), (6) proves \(\mathcal U^+=0\). Moreover \(\mathcal U^-=0\) on this very marking by conjugating (8) at \(\bar z\), since \(g(\bar z)=\overline{g(z)}\) and the reflected conjugation preserves the positive choice at real points. The two fields have continuous jets at the ordinary faces by Appendix B. In particular all boundary graphs \(F_E\) consist of common limits, and a common graph arrives on the indicated open side in full ambient dimension. In detail (2) has nonzero derivative in \(\eta\) at and near this edge, so the graph in the open ball is an ambient holomorphic hypersurface. At an ordinary edge the boundary is transverse to that graph: the complex ruling at fixed \(\xi\) is tangent to the face, and the defining derivative of (2) along it is nonzero. This also follows directly from the ordinary-contact calculation in Appendix A, since varying \(\eta\) at fixed nonzero \(\xi\) corresponds to varying \(u\) at fixed \(w\).

We claim that there is no open set of frames on which **all** ordinary points (1) of Appendix B admit extension of both entries on both lifts. To relate frames to the plane condition, a fixed \(\xi=e^{i\theta}\) yields \(w=R e^{-i\theta}\), hence in the physical plane the anchor \(R(\cos\theta\,e_1+\sin\theta\,e_2)\) and the ruling varying \(u\); its oriented tangent in (1) is the negative of \(-\sin\theta\,e_1+\cos\theta\,e_2\). These plane-and-angle coordinates identify the space of such frames locally diffeomorphically. In particular an open set in the claim would contain an angle interval for some plane of the dense family, and would include extension of \(\mathcal U^+\) across the corresponding \(F_E\) arc at the indicated marking.

A holomorphic extension there restricted to the complexified plane cannot be identically zero as a germ. Otherwise continuation in the connected lifted product of the two punctured disks would imply vanishing on the whole real exterior plane beyond the sphere, impossible by the incident plane and decay. Thus it gives a nontrivial holomorphic equation for \(F_E\) through an edge point. This forces continuation on a subarc. To verify, divide out any finite power of \(\xi-\xi_0\) common to the equation near the point, so the function of \(\eta\) at \(\xi_0\) is not identically zero. Apply Weierstrass preparation in \(\eta\), which applies since the limiting graph value still solves the equation by continuity. Take the square-free part over the field of one-variable meromorphic germs in \(\xi\). Away from isolated poles and zeros of the discriminant and the leading coefficient, all distinct roots are simple holomorphic branches locally. On a sufficiently small neighborhood of a nearby edge point the given continuous graph must follow one branch on the connected inside, hence extend. This contradicts the geometric condition. It proves the claim.

Consequently the conclusions of Appendix B apply, including absence of real extension through the sphere, containment of the open ball by every realizer, and the at-most-one ordinary contact assertion there.

### 4. The known boundary root is regular on a dense set of frames

We verify the required notion of regularity for the actual field, since simplicity of (2) alone would not prove it. On the real wall \(\partial H\), the complex conormal is nonzero on an open dense subset. Otherwise the zero Dirichlet and conormal data on an open patch would force vanishing of the field by extension by zero and unique continuation, contradicting the plane. Directions of these regular points are open dense on the unit sphere by (3). Thus a dense open set of oriented planes meets that direction set. Indeed nearby planes can be obtained by small rotations moving one direction of the plane to a nearby regular one.

Fix such a plane. The radial derivative of \(\mathcal U^+\) at a regular point of its real oval is nonzero since the wall is a positive radial graph. In physical coordinates the gradient there is a nonzero complex multiple of the real unit normal. Thus both \(U^+_u\) and \(\nabla U^+\cdot\nabla U^+\) are nonzero at that point (the plane gradient has a nonzero real direction times a scalar). Consider their product on the irreducible complex plane curve of Section 1 with \(s_0=g(z)\). It is holomorphic and not identically zero. On the graph collar over \(|\xi|=1\) it is continuous to the boundary. If it vanished on any open arc there, one-variable boundary uniqueness would force vanishing on the collar: extend by zero across a subarc and use Morera, or Schwarz reflection of the zero trace. Identity on the irreducible curve would contradict the real point. Hence on a dense set of angles on this plane the marked root is simple for the field in the ruling variable and has nonisotropic first gradient. For these points the arrived graph is indeed the simple field graph: (8) vanishes on the ambient hypersurface, and the nonzero derivative identifies the graphs by local uniqueness up to the boundary. The preceding proof over a dense set of planes gives the asserted dense set of frames. It did not require a condition on the field trace over the inner sphere.

### 5. Excluding every other real zero patch

Suppose a relatively open smooth real surface of zeros in \(|x|>R\) has a point off (3). Shrink to a patch disjoint from (3) with nonzero gradient of the total at all its points, using the same Cauchy uniqueness argument. It is real analytic there by a real quadrature and supplies an ambient common holomorphic graph by complexification of the real identity. Somewhere on this patch the radial derivative is nonzero. Otherwise the radial vector field would be tangent throughout and the patch would contain a radial interval by its flow. Real analytic identity on that entire exterior ray contradicts the plane asymptotic. Take such a point \(x\) and any center plane \(E\) through it with nonzero projection of \(d\). On this plane the point has \(U^+_u U^+_w\ne0\) and \(\nabla U^+\cdot\nabla U^+\ne0\), for the same real normal reason as in Section 4.

On the lifted domain of this plane use the smooth complex curve set \(\mathcal S\) defined in (5) of Appendix B, and the connected component through \(x\) on the physical lift. Write \(D,\gamma\) as in that appendix. Set
\[
      G= D\,\big(Q(z)-f(z)\big)
                        \exp\big(-(\gamma u)^2-(\bar\gamma w)^2\big).
\]
This is holomorphic on the curve. It is nonzero at \(x\) by construction. For fixed sufficiently small \(\epsilon>0\), consider the subharmonic function
\[
           h=\log(|u w|/R^2)+\epsilon\log |G| .
\]
Here we may first multiply \(G\) by a positive constant so that \(|G|\le1\) on the whole curve; this is possible by Appendix B, (3)–(4) and boundedness of \(Q-f\) in the inverted ball. Use \(\log0=-\infty\). Then \(h(x)>0\) for small \(\epsilon\). We have \(h\to-\infty\) at infinity along the curve, and on bounded sets \(h\to-\infty\) wherever \(D\) or \(Q-f\) tends to zero. At joint limits \(|u|=|w|=R\) the upper limit is at most zero, regardless of how many such limits occur.

It follows that a sequence tending to the supremum of \(h\) can be taken to approach an ordinary face with \(D\ne0\) and \(Q-f\ne0\). Indeed a maximizing sequence is bounded, and any interior cluster with nonzero factors belongs to the same component by the local graph property of (5) in Appendix B. Attainment inside forces constancy on the connected curve by the maximum principle. In this case take a sequence leaving compact subsets of that component; a compact positive-dimensional complex curve in this open covering is impossible since both coordinate functions would be constant. Constancy and the same compactness bounds again give an ordinary face limit. All limiting quantities used here are continuous on marked bounded sets by Appendix B or (1).

At this ordinary point the limit is a common graph as in Section 2 of Appendix B. The conditions \(D\ne0\) ensure simplicity along the ruling, on either of the two possible ordinary faces, and nonisotropy. Its family persists over an open set of frames and stays off \(Q=f\) by continuity. By Section 4 some frame in this set has the known simple nonisotropic contact on \(Q=f\) as well. This contradicts the multiplicity bound of Appendix B. We have proved exclusion of every other real surface patch.

Finally the boundary of any realizer lies in \(|x|\ge R\) by Appendix B. Its open part in \(|x|>R\) belongs to (3), since the physical field there is the continuation from infinity. That part cannot be empty: a complete embedded wall contained in the sphere must be the whole sphere and supplies real analytic Dirichlet continuation through it, already excluded. As (3) has strictly positive distance from \(|x|=R\), connectedness gives inclusion of the entire wall in (3). It equals (3) by compactness and openness of the inclusion between embedded surfaces of the same dimension. The bounded material is then identical. This proves the uniqueness assertion.


### 6. Explicit nonempty geometric class

Take any real-symmetric \(f_0\) holomorphic on a neighborhood of the closed ball and satisfying (1), for example a constant in \((0,1)\). Choose a countable dense family of oriented real planes with fixed oriented orthonormal bases. Enumerate them in a sequence in which each recurs infinitely often, and let \(a_j=e_{1,j}+i e_{2,j}\) be the corresponding null vectors. Choose integers \(N_1\ge 8,\ N_{j+1}\ge N_j^3\). For every sufficiently small real nonzero \(\varepsilon\) set
\[
         f(z)=f_0(z)+\varepsilon\sum_{j\ge1} e^{-N_j^{1/3}}
           \big((a_j\cdot z)^{N_j}+(\bar a_j\cdot z)^{N_j}\big).       \tag{9}
\]
Both linear forms are bounded by one on the closed ball, so the series converges there with all fixed derivatives, since derivatives cost only fixed powers of \(N_j\). The result has the required symmetry, and (1) holds by uniform smallness. The real walls approach that of \(f_0\) smoothly as \(\varepsilon\to0\) by the implicit function theorem. The theorem does not assume nonzero \(\varepsilon\) is chosen generically.

Fix one repeatedly selected plane. If \(F_E\) extended holomorphically through an open arc, then
\[
        z(\theta)=
          \frac{e^{i\theta}+F_E(e^{i\theta})}{2}e_1+
          \frac{e^{i\theta}-F_E(e^{i\theta})}{2i}e_2
\]
would be holomorphic in \(\theta\) on a fixed complex neighborhood of a small closed interval there. On the real interval \(L(z)=1\) and \(|F_E|\le b_*<1\). Take a nonnegative smooth cutoff \(\chi\) of positive integral inside the interval, with derivatives bounded by \(C^{m+1}(m!)^2\). For example rescale the zero extension of \(e^{-1/(t(1-t))}\) on \((0,1)\), using Cauchy disks of radius a small multiple of the distance to the nearer endpoint. For \(j\) in the selected subsequence integrate the identity \(Q(z(\theta))=f(z(\theta))\) against \(\chi(\theta)e^{-iN_j\theta}\).

The terms \(Q,f_0\) and all preceding summands are holomorphic on a uniform small complex neighborhood of the cutoff support with combined bound \(C^{N_{j-1}+1}\) by compactness and the bounded vector norms. Thus their integral in this test has modulus at most
\[
                         C^{N_{j-1}+1}e^{-c\sqrt{N_j}}.
\]
Indeed integrate by parts \(m=\lfloor c_1\sqrt{N_j}\rfloor\) times after the product rule and Cauchy estimates, using \(C^m(m!)^2 N_j^{-m}\le e^{-c\sqrt{N_j}}\) for small \(c_1>0\). This is \(o(e^{-N_j^{1/3}})\). All later terms together cost \(o(e^{-N_j^{1/3}})\) by their real bounds and the growth of the sequence. The current conjugate form costs \(O(b_*^{N_j} e^{-N_j^{1/3}})\), whereas the current first form gives exactly
\(\varepsilon e^{-N_j^{1/3}}\int\chi\), a contradiction. This proves the edge condition on every plane of the chosen dense family.

## Appendix B. The physical continuation and multiplicity at an ordinary contact

Here we give the details in separate notation. As above the physical continuation is smooth up to \(|x|=R\), and the hypothesis for the multiplicity assertion is that there is no nonempty open set of frames \(n,v\) (orthogonal real unit vectors) on which both fields on both lifts extend holomorphically at every ordinary point
\[
                       R n+\lambda(n+i v),\qquad |R+2\lambda|>R.       \tag{1}
\]
Use \(U^\pm\) for the two entries of \(\mathcal U\). The continuation, growth and slice calculations do not use the nonextension hypothesis. It is used for the real nonextension and containment conclusions and in the multiplicity argument. In this appendix \(g\) denotes a volume source, unrelated to the square root in the main proof.

### 1. The lifts, real directions and growth

We use the spherical representation of Appendix A. There is also a useful volume representation. Extend the scattered field smoothly inside, unchanged outside the sphere, using the exterior normal jets in a collar, and set \(g=-(\Delta+k^2)s\) for this extension. Such an extension follows by summing the jets times normal monomials divided by their factorials with cutoffs equal to one near zero, supported close enough that the \(j\)-th term has \(C^{j-1}\) norm at most \(2^{-j}\) for \(j>0\), then cutting off on the inner side. Thus \(g\) is smooth and compactly supported in the closed ball, flat at its boundary. By radiation uniqueness
\[
 U^\pm(Z)= e^{\pm ikd\cdot Z}+
     \int_{|x|\le R} g_\pm(x)\frac{\exp(\pm ik r_x)}{4\pi r_x}\,dx,
       \quad r_x^2=(Z-x)^2,\quad g_+=g,\quad g_-=\bar g .             \tag{2}
\]
The marking at \(x=0\) fixes all \(r_x\) by continuation in the real ball. The two lifts are connected to the real end. Indeed for any point write
\[
 Z=e^{i\phi}(a\omega+i b\eta),\quad
    \omega,\eta\text{ real orthogonal unit},\quad a\ge b\ge0,
                      \qquad r_0=e^{i\phi}\sqrt{a^2-b^2}.
\]
Here \(Z^2\ne0\) by avoidance at the center, so \(a>b\), by taking out the phase of the marked root. The minimum distance of its real characteristic circle from zero is \(a-b\). To check, for \(Z=P+iV\) the squared minimum is
\[
              |P|^2+|V|^2-2|P\times V|=(a-b)^2
\]
including the real case. Thus \(a-b>R\), and decreasing \(b\) to zero and then moving the phase to zero gives a path on the specified lift to the physical real end. The volume and surface formulas agree on both lifts by identity. All the same assertions hold locally in complex dimension three before taking plane sections.

At contact with \(a-b=R\), all derivatives in (2) have continuous limits. Indeed for \(x\) in the ball
\[
       |(Z-x)^2|\ \ge\ \operatorname{dist}(x,\mathcal C_Z)^2
                   \ \ge\ (R-|x|)^2                                 \tag{3}
\]
where \(\mathcal C_Z\) is the circle. The squared modulus in the first comparison is the product of \(l^2+(s-|V|)^2\) and \(l^2+(s+|V|)^2\) for the longitudinal coordinate \(l\) of \(x-P\) along \(V\) and perpendicular length \(s\). The lower bound, flatness and dominated convergence give the assertion on bounded sets, since the root for each interior source has its unique limit obtained along the segment from zero. In particular all these estimates hold up to both edges in the plane products below. Smoothness in any closed local product of half-planes used below follows the same way. Derivatives on the boundary refer to these limits.

There is no point of the real sphere through which the exterior continuation has a local real analytic Helmholtz extension. Otherwise one can choose the extension of \(s\) to agree with that solution near a smaller sphere patch, by a smooth cutoff. The support of \(g\) then misses a neighborhood of this patch. At every point of (1) anchored on the smaller patch the characteristic circle touches the ball only at its anchor by Appendix A. Consequently (2) is holomorphic near each such target on both lifts: the squared distances on the compact support are uniformly nonzero locally and the limiting roots are the marked ones by continuation from the adjacent side. This would give a forbidden open set of frames.

Every realizer therefore contains the open ball. Otherwise smooth regular openness gives a point of the ball outside the closed realizer. Join it to infinity in the connected own fluid. The last meeting with the sphere is then in this fluid, whose field agrees on the exterior side there with the ball continuation by Rellich and continuation from the end, contradicting nonextension. For this argument use a path eventually outside a fixed large ball. Hence each realizer's entire fluid lies outside the closed ball, and the same continued field equals its total there and up to its boundary. This uses no joint exterior assumption.

Choose any oriented real plane \(E\) through zero with orthonormal basis \(e_1,e_2\), with \(d\) having nonzero projection on \(E\), and use independent coordinates
\[
    u=Z_1+i Z_2,\qquad w=Z_1-i Z_2,\qquad
    Z=\tfrac12(u+w)e_1+\tfrac1{2i}(u-w)e_2.
\]
Here \(Z^2=uw\) and \(a-b=\min(|u|,|w|)\), by the cross product formula. The domain of the slice is \(|u|,|w|>R\) with the two determinations of \(\sqrt{uw}\). On this slice
\[
          d\cdot Z=\gamma u+\bar\gamma w,\qquad
           \gamma=(d\cdot e_1-i d\cdot e_2)/2\ne0 .
\]
For simultaneous zeros escaping to infinity on either lift let \(M=\max(|u|,|w|), m=\min(|u|,|w|)\). Then \(m/M\to0\). Otherwise on a subsequence with \(m\ge c M\) we have \(r_x=r_0+O(1)\) over the ball, \(|r_0|\ge c' M\), by expanding the root. The product of the two layer bounds is \(O(M^{-2})\) since the imaginary exponents at the center cancel, contradicting the unit product of the plane moduli. In the remaining regime \(|r_x|=O(\sqrt{mM+M})=o(M)\). Estimates (2)–(3) give \(|\Im(d\cdot Z)|=o(M)\) by using the growing plane sign. Thus the imaginary part of the larger coordinate multiplied by its own coefficient \(\gamma\) or \(\bar\gamma\) is \(o(M)\), and
\[
          \Re\big((\gamma u)^2+(\bar\gamma w)^2\big)
                            =|\gamma|^2 M^2+o(M^2).                    \tag{4}
\]
All fixed-order derivatives of (2) on this zero set have at most exponential growth in \(M\), by (3) and flatness. This estimate applies even when one coordinate approaches its edge extremely fast.


### 2. Multiplicity at an ordinary contact

We need the following consequence of Appendix A. At each frame in (1) there is at most one marked point in that range which is a limiting **ambient** common graph, simple in the ruling parameter for \(U^+\), with \(\nabla U^+\cdot\nabla U^+\ne0\) there. Here the common graph is required on the interior side. We give the proof to include the issue of signs.

For a given such graph the simple root and the graph at the ordinary face persist for nearby frames. The field pair is smooth up to this face by (2)–(3), or by Appendix A. The one-sided graph meets the face transversely since the differential of clearance is \(\Re((n+iv)\cdot dZ)\), annihilating the ruling, whereas that ruling derivative of \(U^+\) is nonzero. A smooth extension and the implicit function theorem give a connected smaller side of the first graph. Vanishing of the second component on any interior open part then gives the common identity on the whole side by analytic uniqueness. These same arguments show that if points of true ambient common graphs approach such a simple limiting point from the interior, the limiting graph has precisely this property.

Suppose two distinct parameter values occur. In a small open frame chart they stay distinct. The two ruling derivative vectors must be proportional throughout that chart by Appendix A and the no-open-set hypothesis. We recall the differential argument ruling this out. Write \(w_0=n+iv\), \(u_0=n\times v\), \(y=Rn\), \(P_i=y+\lambda_i w_0\), \(L_i=\ker d U_i^+(P_i)\), for the two marked graphs. The ratio \(\psi_i\) of the second derivative to the first is the restriction to the contact of a holomorphic ratio on the corresponding graph, smooth to its one-sided boundary. Indeed locally use a fixed ambient derivative nonzero on the first entry, since the differentials there are proportional. Its differential on \(L_i\) is complex linear up to the boundary. The maps \(P_i\) have real rank three: on real variations,
\[
             w_0\cdot dP_i=i v\cdot dy,\qquad
 u_0\cdot dP_i=(1+\lambda_i/R)t+i\lambda_i\theta
       \quad\text{if }dy=t u_0,\ u_0\cdot dv=\theta .
\]
The last expression is a real-linear isomorphism to \(\mathbb C\) by \(\Re(1/\lambda_i)+1/R>0\). The coordinates \(w_0\cdot V,u_0\cdot V\) are independent on \(L_i\), since their common ambient kernel is the ruling. After complexifying the real variations of both maps together, their image is exactly
\[
                 (V_1,V_2)\in L_1\times L_2,\qquad
                          w_0\cdot V_1=w_0\cdot V_2 .
\]
In fact the determinant of the two rows acting on \(t,\theta\) is \(i(\lambda_2-\lambda_1)\). Differentiating the common ratio \(\psi_1=\psi_2\) and taking \(V_2=0\) gives that the first ratio differential annihilates \(L_1\cap w_0^\perp\). Thus on the frame chart both the fiber rotation \(X\) sending \(v\) toward \(u_0\) and a smooth lift \(Y_0\) of \(dy=u_0\) at fixed angle kill \(\psi_1\). Their bracket also kills it, and projects onto \(-v\). These three fields span, so the ratio is constant \(c\) on a smaller chart.

The image of this chart is open in the smooth real three-dimensional boundary of the first complex graph by the rank computation. The ratio on the graph must then be constant inside as well. For example in local holomorphic graph coordinates extend the difference from the constant by zero across the smooth face; there is no distributional \(\bar\partial\) boundary term by its zero trace, hence the extension is holomorphic. Now \(U^- -c U^+\) has zero Cauchy data on an interior noncharacteristic graph patch, so vanishes there as an ambient germ by solving the analytic equation recursively in a transverse variable. Continuing on the connected lift contradicts the independent plane terms at the real end, where the two scattered fields tend to zero.

If two different markings occur at the same parameter, the graph continuations on a smaller frame chart must stay at equal parameters by the preceding argument. At these endpoints the average of the opposite-lift pairs vanishes. This average \(\mathcal P\) is entire: (2) gives the planes plus integrals against \(\pm i\sin(k\sqrt Q)/(4\pi\sqrt Q)\). By the elementary spherical integral for the sinc function they are planes plus spherical Fourier transforms of smooth densities. Since the averages vanish on the open boundary patch of the first graph, they vanish on its interior by the same zero-extension argument. But the entire pair cannot have a common complex hypersurface. Indeed project its simultaneous zeros onto the complex two-plane perpendicular to \(d\). When the imaginary part of the projection is bounded and the imaginary longitudinal part becomes unbounded, divide the growing component by its plane modulus. For the spherical integral the resulting integrand is bounded and tends to zero except at a single pole, uniformly in the real part in this estimate. With the whole imaginary part bounded both spherical integrals tend to zero at real infinity, uniformly by compactness of the bounded imaginary shifts and decay for smooth spherical densities (or integrate over latitudes after rotation). Thus the whole preimage of any bounded set of imaginary transverse parts is bounded. The projection on the simultaneous zero set is proper and has finite fibers by one-variable isolation and the growing-plane bound. A two-dimensional irreducible analytic component would project onto the entire complex two-plane: a finite holomorphic map has analytic image of the same dimension, by the proper mapping and dimension theorems, or locally by Weierstrass preparation in the longitudinal variable. This contradicts boundedness over the whole real transverse plane. This proves the assertion including the markings.

### 3. The regular curve set used in the maximum argument

Take the indicated plane \(E\). In its open two-sheeted domain retain just the points with the following properties:
\[
 \begin{gathered}
 U^+=U^-=0,\qquad
     D=U^+_u U^+_w(\nabla U^+\cdot\nabla U^+)\ne0,\\
           U^-\text{ vanishes on the local ambient graph }U^+=0.
 \end{gathered}                                                       \tag{5}
\]
The gradient in \(D\) is in the full ambient space. This set \(\mathcal S\) is a smooth complex curve, possibly disconnected, open and closed relative to the smooth sliced first-zero set with \(D\ne0\). In fact the graph is simple, and the ambient identity propagates in a connected implicit neighborhood. Both projections \(u,w\) are local coordinates. No part of the argument counts isolated coincidences of scalar zeros on the slice.


## Appendix A. Analytic two-root theorem with independent notation

# Two independent contact roots anywhere outside the focal disk of a smooth spherical core

## Statement

For every solid \(H\) considered here, including every competitor, the original sound-soft problem means that \(H\) is a bounded nonempty connected open material with compact connected smooth embedded one-sided complete boundary and connected own exterior \(G_H=\mathbb R^3\setminus\bar H\). Its unique total satisfies
\[
 (\Delta+k^2)U_H=0\quad\text{in }G_H,\qquad
 U_H|_{\partial H}=0\quad\text{from the fluid},\qquad U_H=e^{ikd\cdot x}+s_H ,
\]
where \(s_H\) satisfies the outgoing Sommerfeld condition and \(s_H(R\omega)=e^{ikR}F_H(\omega;d)/(4\pi R)+O(R^{-2})\). Variations of the mathematical experiment use the same boundary and radiation conditions. No joint-fluid connectivity is required.

Fix any \(k>0,d\in S^2\) and one attainable full complex column. Suppose the total at the real end has a Helmholtz continuation to \(|x|>R\), for some \(R>0\), smooth up to the sphere from outside. An arbitrary center can be used after translating the coordinates and adjusting the constant phase. There is **no** Dirichlet assumption on this auxiliary sphere. Denote this field and its reflected conjugate together by \(Y=(U,\bar U)^t\) on real points.

For \(Z=P+iV\), its real characteristic circle is the circle of center \(P\), radius \(|V|\) in the plane normal to \(V\), a singleton if \(V=0\). Use the continuation on the domain where this circle misses the closed ball and is outside it, with either consistent lift defined below. Fix any \(y=R n,\ |n|=1\), and any real unit \(v\perp n\). On the ruling
\[
                Z=y+\lambda(n+iv)
\]
take any two finite marked parameters satisfying
\[
                |R+2\lambda_i|>R,
                 \qquad\text{equivalently}\qquad
                \Re(1/\lambda_i)>-1/R .                              \tag{1}
\]
Suppose at each point the corresponding pair has a common zero on its one-sided limits, with a simple regular common graph on the adjacent open side. That is, a scalar component simple in the ruling parameter defines there a hypersurface of zeros of both entries, reaching the given root. Require the two vectors of derivatives in \(\lambda\) to be linearly independent over \(\mathbb C\). The lifts may be chosen separately at the two contacts.

Then **both entries extend holomorphically through every point of this ruling satisfying (1), on both lifts**. In particular at a ruling with even one nonextendible ordinary point, two such common graphs must have proportional derivative vectors. The result uses neither an additional illumination nor a restriction on the topology of a realizer. It is a conditional analytic continuation criterion. Points with equality in (1) are excluded.

The proof includes an analytic multiplier estimate on supported harmonic exponential integrals. It allows us to move two contacts into one supporting half-plane even if their original ruling parameters have negative real parts. At the end we include the supporting-plane Fourier estimates used in the proof, independently of any archived verdict.

## Proof

### 1. Spherical representation and the change of coordinates

The scattered field has a representation by one smooth outgoing single layer on the sphere and finitely many outgoing multipoles based at zero. For the conjugate use the conjugate densities and incoming kernels. Here is a construction. In the smooth spherical harmonic trace of the scattered field remove the finitely many degrees \(l\) with \(j_l(kR)=0\) by subtracting the corresponding radiating multipoles with radial factors \(h_l^{(1)}(k|x|)/h_l^{(1)}(kR)\), with \(j_l\) the regular spherical Bessel function. Finiteness follows from the fixed-argument series \(j_l(t)=t^l/(2l+1)!!\,(1+O(1/l))\) for \(t\) in a fixed bounded positive range; the Hankel denominator is nonzero by the Wronskian. The remaining trace admits a smooth interior Helmholtz extension by the Dirichlet Fredholm alternative: its pairing with every normal derivative of a Dirichlet eigenfunction vanishes by separation of variables in the ball. Equivalently use the factors \(j_l(kr)/j_l(kR)\) for the remaining harmonics. The continuous glued field has only the single surface source from the jump of its normal derivative. The single layer formula follows by whole-space radiation uniqueness. Choose the density sign so we write plane and multipoles **minus** the layer with kernel \(\exp(\pm ik\sqrt Q)/(4\pi\sqrt Q)\), \(Q=(Z-x)^2\), using bilinear squares.

When the real circle is outside the closed ball, \(Q\ne0\) for every source in the ball. The two simultaneous choices of roots are specified by the sign of \(\sqrt{Z^2}\) at the center and continuation within the contractible ball. They are locally holomorphic in \(Z\); the multipoles, obtained by source derivatives of the fundamental solution or the finite Hankel formula, have the same marking. This defines the two lifts. Changing the lift negates the cosine part of the kernel. The sine divided by \(\sqrt Q\) is entire in \(Q\). All multipoles are holomorphic locally where \(Z^2\ne0\).

For a ruling point as in the statement parametrize circle displacements from \(y\) by \(p\). They satisfy
\[
          n\cdot p=\tfrac12\Re(1/\lambda)|p|^2,\qquad
          |y+p|^2-R^2=(1+R\Re(1/\lambda))|p|^2 .
\]
Indeed \(P-y\) lies in \(V^\perp\), \(p\cdot(P-y)=|p|^2/2\), and the projection of \(n\) into that plane is \(\Re(1/\lambda)(P-y)\). Thus (1) gives just one contact with strictly positive second variation. Also \(Z^2=R(R+2\lambda)\ne0\). The adjacent open side has smooth defining function given by the minimum real exterior signed distance over the circle, by the nondegenerate minimum and separation elsewhere. Its differential at contact is \(\Re((n+iv)\cdot dZ)\). This follows by differentiating \((Z-y_{\rm touch})^2=0\) with the minimizing circle point varying. In particular the ruling directions are complex tangential there.

Fix also a third parameter obeying (1), the proposed continuation point. In coordinates relative to \(y\) write the old position as \(x\), and use new relative coordinates \(Z'\) via
\[
 Z'=\frac{x-\tau x^2 n}{1-2\tau n\cdot x+\tau^2 x^2},\qquad
 x=\frac{Z'+\tau (Z')^2 n}{s(Z')},\qquad
 s(Z')=1+2\tau n\cdot Z'+\tau^2(Z')^2 .
\]
Choose \(-1/(2R)<\tau<0\) sufficiently close to the left endpoint that \(\Re(1/\lambda_i)>2\tau\) at all three parameters. The real ball is mapped smoothly to the ball tangent at zero with center \(-R' n\) and radius \(R'=R/(1+2R\tau)\), by substituting in \(2R n\cdot x+x^2\le0\). The parameters change to \(\lambda_i'=\lambda_i/(1-2\tau\lambda_i)\) with positive real parts. The identity
\[
                (x_1-x_2)^2=\frac{(Z'_1-Z'_2)^2}{s(Z'_1)s(Z'_2)}
\]
shows that the open sides correspond locally since \(s\ne0\) at these points, including on the source ball. A zero quadratic distance to the closed real ball is exactly a circle intersection with that ball. The center choices therefore correspond to the two local determinations.

From now on omit primes in the transformed chart and use \(X,T\) along \(n\) and the real tangent plane. Multiply the pair by the local common factor \(s(Z)^{-1/2}\), with either determination fixed locally. On each of the three patches, the result equals a holomorphic vector plus a fixed sign times the vector
\[
 -\int_{\Gamma}\frac{\cos\sqrt{k^2 (Z-Y)^2/(s(Z)s(Y))}}
                         {4\pi\sqrt{(Z-Y)^2}}\ q(Y)\,dS_Y,              \tag{2}
\]
where \(\Gamma\) is the transformed sphere and \(q\) is the original vector density pulled back times \(s(Y)^{-3/2}\). Indeed the surface Jacobian is \(s(Y)^{-2}\). The transformed root in (2) is the supporting-side determination specified below and the relative sign is constant over the whole source sphere by connectedness. This argument also treats both lifts. Multiply each pair separately by its corresponding sign so that its layer is exactly (2). Signs and Kelvin factors are common to both entries, so zero graphs and independence are preserved, including the nonzero derivative from the change of parameter.

Let \(u=n\times v\), and use \(a=X+i v\cdot T,\ b=X-i v\cdot T,\ z=u\cdot T\). The positions now considered have \(a=z=0,\ \Re b>0\). For \(\Re a,\Re b>0,\ z\) real the source square root is the supporting-side one, continued from the positive square root in the real exterior. Indeed \(A=a-a_Y\), \(B'=b-b_Y\) have positive real parts and
\[
         \sqrt{(Z-Y)^2}=\sqrt{B'}\,\sqrt{A+(z-z_Y)^2/B'}
\]
with right half-plane roots. One-sided smoothness also on the full nearby ordinary boundary follows by integration by parts: the derivative of \((Z-Y)^2\) in a real source coordinate along \(v\) at contact is \(-i b\), with nonzero imaginary part. Transfer differentiations of the scalar radical kernel to this coordinate by dividing by its nonzero derivative, with the other analytic factors differentiated in the usual way. Use a local cutoff. After any fixed number of differentiations the remaining singularity is bounded by a constant times \(|\Im (Z-Y)^2|^{-1/2}\), uniformly integrable by that same source coordinate change. Away from its zero slice passage to the limit is continuous, and the remainder of the sphere is separated. This gives the asserted smooth jets on smooth boundary charts.

Use one constant invertible component basis making the first component simple at both roots, and write \(Y_i\) for the respective signed transformed pairs in this basis (the subscript \(i\) now labels the patch). Let \(\gamma_i\) be small fixed positive circles in the right \(b\)-half-plane about these roots. For \(a=it,\ z\) real near zero and for \(v\) on a small interval about its initial direction we have
\[
            \frac{1}{2\pi i}\int_{\gamma_i} Y_{i,2}/Y_{i,1}\,db=0.     \tag{3}
\]
To see this, the simple graph on the open side is parametrized locally by \(a,z\); the defining differential of the contact face on it is a nonzero multiple of \(d\Re a\) at the base (or directly use the transformed ball). Hence it has a connected one-sided neighborhood by the smooth implicit function theorem on extensions of the smooth jets. The common identity propagates on that side by analytic uniqueness. For nearby frames and \(\Re a>0,\ z\) real the unique simple first zero inside the circle is on the same graph, since the entire parameter box there is on the supporting side and the graphs are locally unique. Equivalently first continue on a small interior box and then throughout the adjacent connected parameter patch. The boundary limit gives (3); denominators on the circles stay uniformly separated from zero. No equation for the pair off these two charts has been assumed.


### 2. Analytic multipliers from derivatives of a single spectrum

At the fixed support write \(Y=(X,T)\) and
\[
 E_p(Y)=e^{r X+i p\cdot T},\quad r=|p|,\qquad
 C_A(p)=\int_\Gamma E_p(Y) A(Y) q(Y)\,dS_Y,\quad C=C_1.               \tag{4}
\]
In this proof \(A\) ranges over functions bounded by one and holomorphic on a fixed complex neighborhood of the sphere, which can be decreased a fixed amount. The norm and constants can absorb any fixed change of field basis. We claim that for \(r\) sufficiently large and any fixed sufficiently small \(\delta>0\), \(N=\lfloor\delta r\rfloor\), there are coefficients with
\[
 C_A(p)=\sum_{|\gamma|\le N} c_\gamma(p,A)\partial_p^\gamma C(p)
                       +O(e^{-c_\delta r}),\qquad
 |c_\gamma|\le C_0^{|\gamma|+1} .                                    \tag{5}
\]
The constants except the exponential rate can be taken uniform as \(\delta\) decreases. This assertion is independent of the zero equations. We prove it since an absolute estimate of a differently weighted source integral need not transfer a directional exponential bound.

Let \(v=p/r\), \(\mathcal D=\partial_X+i v\cdot\partial_T\). The analytic wall has graph \(X=f(T)=O(T^2)\) at the support. In variables \(H=T-i v X,\ S=X-F(H)\), its equation is \(S=0\) by analytic inversion and \(\mathcal D=\partial_S\). Construct holomorphic amplitudes \(b_j\), \(j\ge0\), by
\[
            2\mathcal D b_j=-\Delta b_{j-1},\quad b_{-1}=0,\qquad
            b_0|_\Gamma=A,\quad b_j|_\Gamma=0\ (j>0).                \tag{6}
\]
Here and below the conditions on the graph are local. On a uniform small polydisk \(\|b_j\|\le C_1^{j+1}j!\). In detail use coefficientwise majorants in \(w=S+H_1+H_2\); the Laplacian in these coordinates has order two and coefficients majorized by \(K/(1-cw)\) for fixed large \(c,K\). The initial function is majorized by \(K/(1-cw)\). Induct with \(K D^j j!(1-cw)^{-1-2j}\). At the step to \(j\), two derivatives cost \(O(j^2)\) and add two to the exponent; the coefficient adds one, and the primitive in \(S\) removes one and costs \(O(1/j)\). Lower derivative orders fit the same bound. Enlarge \(D\) and shrink the polydisk, uniformly in \(v,A\); the analytic changes at the origin have uniformly bounded inverses on small polydisks. Thus in the original \(X,T\) coordinates the absolute sums of homogeneous coefficients of degree \(l\) are bounded by \(C_2^{j+l+1}j!\). Write \(b_j(0,T)=\sum_\gamma b_{j\gamma}(iT)^\gamma\), at the **plane** \(X=0\).

Set \(H_\gamma=E_p^{-1}\partial_p^\gamma E_p\). For \(a_0=|\gamma|\), this is a polynomial in \(r^{-1}\) with coefficient of \(r^{-h}\) homogeneous in \(Y\) of degree \(a_0-h\), \(0\le h\le a_0\), of absolute coefficient sum at most
\[
                C_3^{a_0+1} a_0!/(a_0-h)! .
\]
Indeed take the coefficient of \(\xi^\gamma\) times \(\gamma!\) in
\(\exp((|p+\xi|-r)X+i\xi\cdot T)\), using the holomorphic square root near \(p\). Scale \(\xi=r\eta\) and take the term of exponential order \(a_0-h\), using Cauchy on a fixed small \(\eta\)-polydisk. At \(X=0\) the polynomial is just \((iT)^\gamma\). Since each \(\partial_p^\gamma E_p\) is harmonic in \(Y\), its amplitude coefficients satisfy the recurrence in (6) with the corresponding plane data, by equating powers of \(r^{-1}\) at fixed \(v\).

Form the polynomial
\[
       \sum_{j+|\gamma|\le N} r^{-j} b_{j\gamma} H_\gamma
                          =\sum_{a=0}^N r^{-a} P_a(Y).
\]
Each \(P_a\) has degree at most \(N-a\). These coefficients obey the same recurrence and have plane values equal to the truncations of \(b_a(0,T)\) through that degree. In fact \(P_a\) equals the Taylor polynomial of \(b_a\) through degree \(N-a\). Induct in \(a\): for \(a=0\) use the constant transport equation, and at each next step the Laplacian lowers the previous available order by two and the transport primitive from the plane restores one. Uniqueness of the polynomial with those plane data and that \(\mathcal D\)-derivative follows from transversality to the plane.

On a small fixed patch of \(\Gamma\) the sum of the errors is therefore bounded by
\[
       C\sum_{a=0}^N (C_4/r)^a a!\,(C_4|Y|)^{N-a+1}
                           \le C e^{-c_\delta r},
\]
choosing the patch and then \(\delta\) sufficiently small. Here \(\sum r^{-a} b_a=A\) exactly on the patch. Off that patch \(X\le-c'<0\). The polynomial and \(A\) there cost at most \(C_5^{N+1}\) by the same Taylor bounds and \(a!/r^a\le1\), absorbed by the support gap after decreasing \(\delta\). Integrate after multiplying by \(E_p q\) and use \(c_\gamma=\sum_{j\le N-|\gamma|}r^{-j}b_{j\gamma}\); the geometric bound in (5) follows at once. This proves (5).

### 3. Passing a saturated exponential estimate to every multiplier

Let \(F\) be nonnegative, smooth on the unit circle and extended homogeneously of degree one, with \(F(0)=0\). Its support in angle will be small. For \(B>0\) put
\[
 G_B(p)=B F(p)/(B+F(p)),\qquad W(p)=\exp(\varepsilon G_B(p)).
\]
Fix \(d_0\ge 5\). For a small number \(0<A_*<1\) and a large integer \(N_0\), suppose
\[
           |C(p)|\le A_*(1+r)^{-d_0} W(p)^{-1},\qquad r\ge N_0/8.    \tag{7}
\]
All constants in the following bound are independent of \(A_*,N_0,B,\varepsilon\), provided \(N_0\) is sufficiently large depending on \(A_*\) and \(0\le\varepsilon\le\beta^2\) for sufficiently small \(\beta\):
\[
          |C_A(p)|\le C_6 A_* (1+r)^{-d_0} W(p)^{-1},\qquad r\ge N_0/4 .
                                                                         \tag{8}
\]
Uniformly for all \(A\) there is arbitrary real rapid decrease, also for each fixed number of derivatives, by the strict support gap and integration by parts in direction \(p/r\) on the graph. For complex \(p'\) with \(|p'-p|\le c r\) the same argument gives
\[
    |C_A(p')|\le C_M(1+r)^{-M}\exp(C|\Im p'|^2/r).                   \tag{9}
\]
Indeed \(\Re\sqrt{p'\cdot p'}\ge c' r\) and \(X\le-c''|T|^2\); complete the square, retaining a strict gap outside the graph. The full phase derivative on the graph in the real frequency direction has modulus bounded below by \(c' r\), and higher derivatives cost \(O_j(r)\). The same bounds apply to \(C\).

For \(m\ge1,\ m\le\delta r\) put \(\alpha=\max(\beta,\sqrt{m/r})\). We may take \(\beta>0\). The estimate (7) implies
\[
       |\partial_p^\gamma C(p)|\le C A_* (1+r)^{-d_0}
                          W(p)^{-1}(C\alpha)^m,\qquad |\gamma|=m.     \tag{10}
\]
Here are details of the complex interpolation. We have \(|\nabla G_B|\le C\), \(|\nabla^2 G_B|\le C/r\) uniformly away from zero, by the chain rule and \(|\nabla F|^2\le C F/r\), the latter by the nonnegative smooth angular function and Taylor's inequality. At any real center near \(p\) restrict the spectrum to a complex line of real unit direction. Multiply by the exponential of the real affine tangent of \(\varepsilon G_B\) minus \(C\varepsilon\zeta^2/r\) in line displacement \(\zeta\). On the diameter of a disk of radius \(c\alpha r\) the result divided by \(C A_*(1+r)^{-d_0}\) is bounded by one by (7). On the semicircle the log modulus is at most \(C\alpha^2 r\) by (9), increasing the lower bound on \(N_0\) depending on \(A_*\). Both halves of the disk have harmonic measure of their circular arc bounded by \(C|\Im\zeta|/(\alpha r)\) in the inner half disk, by odd reflection from the diameter and scaling. The subharmonic bound at imaginary displacements at most \(c' m/\alpha\) is thus \(Cm\) for a small fixed \(c'\). At real shifts of this size the log weight costs \(O(\varepsilon m/\alpha)=O(m)\). Taking real centers at the real parts of the proposed complex displacements gives the bound on a complex polydisk of radii \(c''m/\alpha\). Cauchy's estimate gives (10). The diameter ranges stay above \(N_0/8\) by the choice of small constants.

Now take \(\delta\) in (5) small enough that the geometric factors in (10) and (5) are summable in \(m\), also taking \(\beta\) small. The constants in (10) can be fixed before these choices. Further decrease the upper bound on \(\beta\) so that \(\varepsilon G_B(p)\le c_\delta r/2\). The exponential error in (5) is absorbed for \(N_0\) large, proving (8). In particular the same interpolation procedure with (8) as the diameter bound applies to all these spectra above a slightly larger threshold.


### 4. The local Fourier series with analytic coefficients

From now on let \(\lambda\) denote a continuous Fourier variable. For real \(t,z\) near zero, \(a=it\), and \(b\) on a fixed compact part of \(\Re b>0\), the harmonic part of (2), meaning the cosine replaced by one, has symbol
\[
 D_{A,h}(\lambda,\xi;b)=
     -\frac{\lambda^{-h}}{8\pi^2\lambda}\, e^{-b\theta}
             C_A\big((\lambda-\theta)v-\xi u\big),\qquad
          \theta=\xi^2/(4\lambda),                                    \tag{11}
\]
with \(A=1,\ h=0\), integrated over \(\lambda\ge\lambda_0,\ \xi\in\mathbb R\) against \(e^{-i\lambda t+i\xi z}\,d\lambda\,d\xi\), modulo holomorphic functions. Take \(\lambda_0\) large and fixed. The full (2) is the same expression plus terms with \(h\ge1\) and normalized \(A\) as in Section 2, each multiplied outside its Fourier integral by a holomorphic coefficient. At order \(h\) their summed uniform coefficient bounds on a fixed complex target neighborhood are at most \(C^{h+1}/h!\), also allowing dependence on \(v,b\). Choose these neighborhoods on the three patches separately, always avoiding \(s(Z)=0\).

Indeed for independent squared wave number \(H\) the kernel representation with \(A'=a-a_Y,\ B'=b-b_Y,\ z'=z-z_Y,\ Q=A' B'+(z')^2\) uses
\[
 \frac1{8\pi^2}\int_{\lambda_0}^{\infty}\int_{\mathbb R}
       e^{-\lambda A'-B'(\xi^2-H)/(4\lambda)+i\xi z'}\,
                                  \frac{d\xi\,d\lambda}{\lambda}.
\]
For positive real parts of \(A',B'\) and real \(z'\), integrate first the Gaussian to obtain \(\sqrt\pi/(4\pi^2\sqrt{B'})\) times the integral of \(\lambda^{-1/2}\exp(-\lambda Q/B'+H B'/(4\lambda))\). On expanding the last exponential in \(H\) use, with \(s_0=Q/B'\),
\[
 \int_{\lambda_0}^\infty \lambda^{-1/2-j}e^{-\lambda s_0}\,d\lambda
 =\Gamma(1/2-j)s_0^{j-1/2}
   -\sum_{l\ge0}\frac{(-s_0)^l\lambda_0^{l+1/2-j}}{l!(l+1/2-j)} .
\]
This follows by integration by parts from the Gaussian integral at \(j=0\). The half-integer denominators give normally convergent remainder series, holomorphic for bounded \(H\), \(\Re B'>0\), all \(A',z'\). The identity \(\Gamma(1/2-j)=(-4)^j j!\sqrt\pi/(2j)!\) gives \(\cos\sqrt{HQ}/(4\pi\sqrt Q)\) for the other terms with the required branch. Substitute \(H=k^2/(s(Z)s(Y))\). At order zero in \(\exp(B'H/(4\lambda))\) the source exponent is
\((\lambda+\theta)X_Y+i((\lambda-\theta)v-\xi u)\cdot T_Y\);
the real frequency has length \(\lambda+\theta\). At positive order \(h\) take the source multiplier \((b-b_Y)^h/s(Y)^h\), normalized in its fixed analytic neighborhood, and the target factor \(s(Z)^{-h}\) with the scalar constants. This proves (11) with the stated coefficients. Absolute convergence first on the strict side, then uniform rapid decrease by (9), justifies the smooth limits. The formulas on complex target neighborhoods used for remainders concern the analytic factors only, until decay of the main spectra is established.

Here are details of the sampling used below. For \(1\le\omega\le2\), large integer \(N_0\), and small fixed \(c_*>0\), replace each continuous integral modulo an analytic function near the origin by the smooth series
\[
 T_{A,h}=\omega\sum_{\substack{l\ge N_0,\ j\in\mathbb Z\\
                              |j|\le c_*\omega l}}
           D_{A,h}(\omega l,j;b)e^{-i\omega l t+i j z}.              \tag{12}
\]
Its real absolute coefficient sum tends uniformly to zero as \(N_0\to\infty\); it is analytic off the torus origin. The local remainders and the analytic bounds off any fixed neighborhood of the origin are uniform for fixed \(N_0\) in all these parameters including \(A,h\).

For the proof, on complex shifts of \(\lambda,\xi\) of size at most \(\eta\lambda\), with real initial \(\lambda\ge\lambda_0\), the symbol in (11) has bound
\[
                    C\exp(C\eta^2\lambda-c_2\xi^2/\lambda).            \tag{13}
\]
In fact the argument of \(C_A\) moves by \(O(\eta(\lambda+\xi^2/\lambda))\) and its analytic square root remains \(\lambda+\theta\) in the shifted variables. Use (9) and absorb the \(\eta^2\xi^2/\lambda\) loss and the change \(O(\eta(\xi^2/\lambda+|\xi|+\eta\lambda))\) of the Gaussian exponent into the displayed bounds. The factor \(\lambda^{-h}\) has modulus at most one on these complex neighborhoods. The same exponential estimate with polynomial prefactors holds for any fixed derivatives by Cauchy on small disks. At shifts of size at most \(M\log\lambda\) with any fixed \(M\) we still have arbitrary polynomial decrease for \(|\xi|\le C\lambda\) by (9) and the Gaussian, also for fixed derivatives.

For detail on localization, smooth the lower end of the \(\lambda\) cutoff on a fixed compact interval. This changes the integral by an analytic function because of Gaussian decay in \(\xi\). The resulting spectrum is Schwartz on the real plane. Its inverse integral is analytic off the origin and on \(|(t,z)|\ge r_0>0\) extends to complex balls of a fixed radius there with bound \(C_{r_0}(1+|(t,z)|)^{-4}\). To see this first multiply by \((1+t^2+z^2)^2\) by integrating by parts on the spectrum. The compact \(\lambda\)-transition is bounded on fixed small strips. Above that transition, for center \(w=(t,-z)\), deform the two frequency coordinates by the imaginary vector \(-i\eta\lambda w/|w|\). The damping from the phase is \(e^{-\eta\lambda|w|}\), which dominates (13) for \(\eta\) small depending on \(r_0\), even with small complex changes of \(w\), using the remaining Gaussian for the \(\xi\) term. The finite lower edge swept out by the deformation has bounded integral by the same Gaussian and nonpositive real phase at the center. The deformation is justified on truncated rectangles by Stokes for the holomorphic two-form. On the moving end at \(\lambda\to\infty\) for intermediate shift size \(\eta'\lambda\), the near-zero shift portion \(\eta'\lambda\le M\log\lambda\) admits arbitrary polynomial decay by the same integration by parts on the source chart for \(|\xi|\le C\lambda\), since the imaginary part of the phase derivative remains comparable with \(|p|\), and (13) away from this range is Gaussian. On the rest take \(M\) large and use the phase damping. The \(\xi\)-ends go to zero by the Gaussian at each fixed finite \(\lambda\) truncation. First prove equality at real centers, then use the deformed representation for the local holomorphic extension. Division by \((1+t^2+z^2)^2\) gives the asserted bound.

Periodize this inverse integral with periods \(2\pi/\omega,2\pi\). All noncentral copies sum analytically near zero by the bound just obtained. Fourier integration of the periodization gives the sampled coefficients with factor \(\omega\) in (12), by ordinary Fourier inversion. Removing any remaining finite lower band of longitudinal indices changes it by an analytic function. Removing the indicated off-cone terms changes it by another analytic function by the real Gaussian bound. This proves all assertions, including uniform smallness by real rapid decrease.

### 5. A torus product estimate

For clarity we give the nonlinear Fourier argument explicitly, adapting the supporting-plane calculation of the native investigation (Propositions 265–267). The labels S1–S4 below are local to this section. Temporarily write \(N=N_0\), \(A=A_*\), and \(n\) in Fourier indices for an integer, unrelated to the support normal. Use any of the scalar tails in (12), with either component, any normalized source multiplier and any \(h\ge0\). We write \(C_{\rm src}\) for the corresponding scalar spectrum in (11). By (8)
\[
         |C_{\rm src}(p)|\le C A(1+|p|)^{-d_0} W(p)^{-1},
                     \qquad |p|\ge N/4 .                                \tag{S1}
\]
Take \(0<\beta\) small, \(\beta N\le1\), \(0\le\varepsilon\le\beta^2\). Write \(Z_1=e^{-i\omega t}-1,\ Z_2=e^{iz}-1\), and let \(Z^s\) be any product of \(s\) such factors. For \(j\ge1,\ s\ge0,\ j+s\le c\beta^2 L\), with a small fixed \(c\), we have
\[
 |[Z^s T_1\cdots T_j]_{L,0}|
 \le (C A)^j(C\beta)^s(1+L)^{-d_0-1}\, W(Pv)^{-1},\qquad
      P=\omega L,\quad 1\le\omega\le2.                               \tag{S2}
\]
Brackets denote Fourier coefficients on this torus in the convention of (12). Uniformity includes \(b\) on the indicated compact sets, and all \(h\), since each extra factor \((\omega l)^{-h}\) is at most one in modulus even on the complex disks used below. The constants are independent of \(A,N,\beta,\varepsilon,B,\omega\) under our choices. We always test in the direction \(v\) chosen anew at the output.

For \(l\ge N\) set \(p_{ln}=(\omega l-(n^2)/(4\omega l))v-nu\).

Put \(D=(i/\omega)\partial_t\), so its eigenvalue on a series term is \(l\). For \(m\ge0\), the coefficient of \(Z^m D^m T\) at indices \((l,n)\) is a mixed backward difference of order \(m\) of \(l^m[T]_{l,n}\), up to sign. It vanishes for \(l<N\). We claim that for \(l\ge N\) its absolute value is bounded by
\[
 CA(1+l)^{-d_0-1}(C\beta)^m(l+m/\beta^2)^m
 \max_{\mathcal I}\left\{ W(p_{l'n'})^{-1}e^{-c_1(n')^2/l'}\right\},   \tag{S3}
\]
where \(\mathcal I\) uses lattice indices in the tail cone and cutoff with \(0\le l-l',n-n'\le m\) (both differences in this interval). An empty maximum means zero. The constants in the Gaussian can be decreased a fixed number of times. For \(m=0\) this follows immediately from (S1) and (11).

Here are details of the gain for \(m>0\). If \(m\ge c_0 l\) with a fixed small \(c_0>0\), the triangle estimate on differences suffices, since \((1+l)/(1+l')\le1+m\) and \(\beta(l+m/\beta^2)\ge m/\beta\). The same estimate works when \(l\le 2N\) since \(\beta l\le2\). For remaining indices with \(|n|\ge c_* \omega l/2\), take \(c_0\) small enough that all contributing \(|n'|\ge c_* \omega l/4\). Retain half the real Gaussian and use the other half \(e^{-c_2 l}\). This pays for \((C\sqrt{m/l})^m\) since \((m/2)\log(l/m)\le c_2 l+C_2 m\) with a fixed \(C_2\). In every case \(\sqrt{m/l}\le \beta+m/(\beta l)\). Thus the sharp cutoff causes no boundary loss. In the remaining case \(m<c_0l,\ |n|<c_*\omega l/2,\ l>2N\), the whole difference rectangle is in the uncut range.

To bound derivatives on this rectangle set \(\alpha=\max(\beta,\sqrt{m/l})\). Work at any real point of the rectangle in the two frequency variables, using the same formula for the symbol without the lattice sampling. Its frequency \(p_0\) has length comparable to \(l\). We first show that within complex displacements \(O(m/\alpha)\) in these variables the continued spectrum satisfies
\[
 |C_{\rm src}(p)|\le CA(1+l)^{-d_0}W(p_0)^{-1} e^{C m}.                      \tag{S4}
\]
For clarity, real rapid decay and (9) of Section 3 can be combined to the stronger bound
\[
 |C_{\rm src}(p)|\le CA(1+l)^{-d_0}\exp(C|\Im p|^2/l)
\]
for real part comparable to \(l\) and \(|\Im p|\) a sufficiently small fraction of \(l\), by increasing the lower bound on \(N\). Indeed integration by parts on the wall chart along the real tangential frequency still has denominator comparable to \(l\), the derivatives of the exponent are \(O_j(l)\), and the modulus has the completed-square bound. Use more than \(d_0\) integrations, with the off-chart strict gap retained. This avoids any interpolation loss in polynomial factors.

In these two frequency variables take any real center near the rectangle and restrict to a complex line through it with real unit direction, variable \(\zeta\). The log weight \(\varepsilon G_B(p)\) on the real interval has a real affine tangent with error at most \(C\varepsilon|\zeta|^2/l\), by the derivative bounds and the rational frequency parametrization. Multiply the spectrum by the exponential of that affine function minus \(C\varepsilon\zeta^2/l\), and divide by \(CA(1+l)^{-d_0}\). Its modulus on the real diameter is at most one by (S1). On the semicircle of radius \(c_3\alpha l\) it is bounded by \(\exp(C\alpha^2 l)\) using the preceding complex bound and \(\varepsilon\le\alpha^2\). In the inner half disk the harmonic measure of the circular arc is at most \(C|\Im\zeta|/(\alpha l)\), by scaling and odd reflection of the harmonic measure across the interior diameter. Apply the two-constants estimate in both halves. At imaginary displacements at most \(c_4 m/\alpha\) this gives the exponent \(Cm\). Real motions of the center of this size cost at most \(C\varepsilon m/\alpha\) in log weight. Taking the real center at the real part of any proposed complex argument gives (S4) for a fixed small radius factor, sufficient for bidisk Cauchy estimates.

On the same bidisk the Gaussian factor in the symbol has bound \(C\exp(-c n^2/l+Cm)\), by absorbing the mixed term and using \((m/\alpha)^2/l\le m\). The \(l^m\) multiplier costs at most \((Cl)^m\). Derivatives of total order \(m\) thus cost at most \(m!(C\alpha/m)^m\le (C\alpha)^m\) times these bounds. Express the differences as unit-step integrals of the derivatives. The weight at the rectangle and at a lattice corner differs by at most \(e^{Cm}\), and the Gaussian comparison costs at most \(e^{Cm}\) upon decreasing its constant. Since \(\alpha l\le\beta(l+m/\beta^2)\), (S3) follows.

We next distribute these gains without selecting a distinguished large internal frequency. Apply \(D^s\) to the whole expression on the left of (S2), then divide its target coefficient by \(L^s\). Say \(r\) derivatives hit the \(s\) factors of \(Z^s\). There are at most \(\binom{s}{r}s^r\) choices of these derivatives and their assigned factors, all differentiated nonconstant terms being unit monomials or zero. At least \(s-r\) undifferentiated factors remain. Distribute one of these to each derivative hitting a tail. Reserve any extra \(Z\)'s as ordinary trigonometric polynomials. The resulting monomial shifts have size at most \(s\) in each coordinate and total absolute coefficient cost at most \(2^s\). For the \(j\) tails the derivative counts \(m_i\) sum to \(s-r\), with multinomial coefficients, and (S3) applies individually.

In every convolution term \(\sum l_i\) is between \(L-s\) and \(L\), and the corresponding maximizing \(l'_i,n'_i\) of (S3) satisfy \(|\sum l'_i-L|+|\sum n'_i|\le 4s\). To compare weights use homogeneity **before saturation**. For those indices,
\[
 F(p_{l'_i n'_i})=\omega l'_i F(v)-n'_i\partial_u F(v)
                  +O((1+(n'_i)^2)/l'_i).
\]
Summing, and using subadditivity and monotonicity of saturation, gives
\[
 G_B(Pv)\le\sum_i G_B(p_{l'_i n'_i})
                   +C\left(s+j+\sum_i(n'_i)^2/l'_i\right).
\]
Consequently the weight factors can be replaced by \(W(Pv)^{-1}e^{C(s+j)}\) times a remaining Gaussian, for sufficiently small \(\beta\). The remaining Gaussian is treated below before summing the indices.

The factors in the derivative sum obey, with \(x^{\overline h}=x(x+1)\cdots(x+h-1)\),
\[
 (l_i+m_i/\beta^2)^{m_i}
        \le C^{m_i}\beta^{-2m_i}(1+\beta^2 l_i)^{\overline {m_i}}.
\]
This follows by comparing the \(j'\)-th factor to \((\beta^2 l_i+m_i)j'/m_i\). The multinomial sum of the rising factorial products is
\((j+\beta^2\sum l_i)^{\overline {s-r}}\), by expanding \((1-x)^{-\gamma}\). After the powers of \(\beta^{-2}\) this costs at most \((C L)^{s-r}\) under the size condition in the statement.

For the Fourier convolution estimate one may separate the Gaussian from this multinomial sum uniformly, even for \(m_i>l_i\). Indeed (S3) with \(n'_i\) in the cone implies \(|n_i|\le C l_i+m_i\). For \(|n_i|\le 2 C l_i\) the inequality \(n_i^2/l_i\le C'((n_i')^2/l'_i+m_i)\) follows by splitting \(m_i\ge l_i\) and its complement. For larger \(|n_i|\) the factor \(e^{-c_5|n_i|}\) can be inserted at cost \(e^{C' m_i}\). Thus independent summable factors can always be retained of the form
\[
                 (1+l_i)^{-d_0-1}
          \exp(-c_6\min(n_i^2/l_i,|n_i|)).
\]
Their convolution at the shifted target is bounded by \(C^j(1+L)^{-d_0-1}\): one longitudinal index is at least \((L-s)/j\), use its pointwise bound and sum the others in \(\ell^1(\mathbb Z^2)\), absorbing the polynomial in \(j\). This bound does not depend on the particular allocation of the order, and the rising-factorial sum above applies pointwise before summing the indices.

Combining and dividing by \(L^s\), the remaining factor is at most
\[
       C^s\sum_{r=0}^s\binom{s}{r}(s/L)^r\beta^{s-r}
                  \le(C'\beta)^s .
\]
This proves (S2).

### 6. Two residues and the uniform exponential bound

Keep \(N=N_0,\ A=A_*\), and use \(F\) supported on a sufficiently small angular interval about the given direction, positive on a smaller interval. For each of the two circles in (3) write the corresponding field as \(H+T\), dropping the patch index for this calculation. Here \(T\) is the sum of all tails in (12) with their analytic coefficients from Section 4; it includes the harmonic tail with multiplier one. Thus \(H\) is holomorphic near the real rectangle, uniformly in \(v,\omega,b\) for fixed \(N\), and \(T\) is uniformly small there on the real rectangle for large \(N\). The first entry \(H_1\) stays uniformly separated from zero on the circles, with bound independent of large \(N\). Shrink analytic neighborhoods depending on \(N\) to retain these bounds to a fixed factor. Expand the quotient on the real rectangle as
\[
 \frac{H_2}{H_1}
   +\frac{T_2}{H_1}-\frac{H_2T_1}{H_1^2}
   + \sum_{j\ge2}\left(
      \frac{H_2(-T_1)^j}{H_1^{j+1}}
       +\frac{T_2(-T_1)^{j-1}}{H_1^j}\right).
\]
Expand each \(T\) into its analytic coefficients times the individual periodic tails. Summed over all multiplier choices for a fixed \(j\), the suprema of the coefficients on the analytic neighborhood are bounded by \(K^{j+1}\), \(K\) independent of \(N\), because \(\sum_h C^{h+1}/h!\) is finite. Expand these analytic coefficients in \(Z_1,Z_2\) from Section 5. The sums of absolute Taylor coefficients at degree \(s\) are bounded by \(K^{j+1}D_N^s\), for \(D_N\) finite at each fixed \(N\). The coordinates are uniformly comparable for \(1\le\omega\le2\).

We justify passage from this **local** identity to estimates of global Fourier coefficients. Choose a small inner box and a larger box strictly inside the real patch, in torus coordinates \((\omega t,z)\), on which the Taylor tails of any such coefficient beyond order \(S\) are bounded by \(K^{j+1}2^{-S}\). Use a cutoff equal to one on the inner box supported on the larger, bounded between zero and one and with derivatives in the first coordinate of order \(h\le M\) bounded by \((C_N M)^h\). For instance convolve the indicator of an intermediate box with \(M\) normalized short intervals of width proportional to \(1/M\) in each variable and a smaller smooth mollifier, staying within the margins. Differentiating one interval per derivative proves the estimate. The cutoff is understood as a function on the real torus.

Take \(M=\lfloor c_N L\rfloor\) with \(c_N>0\) small. The analytic term with \(j=0\), times the cutoff, has coefficient at \((L,0)\) bounded by \(C_N e^{-\tau_N L}\) by integrating by parts \(M\) times and using Cauchy bounds. For \(j\ge1\) truncate the expansion at \(j\le J,\ s\le S\), with \(J=S=\lfloor\kappa L\rfloor\) and \(\kappa>0\) small. Since the tails have arbitrarily small real sup norm for large \(N\), the errors on the larger box are \(O(2^{-S}+2^{-J})\), after taking \(N\) sufficiently large independently of \(\kappa\). Now replace the cutoff by one on the truncated terms. The difference is supported away from the origin. There the periodic tails are analytic with fixed uniform bounds depending on \(N\), by Section 4. All estimates are taken after summing the absolute analytic coefficient bounds for the individual tails. Thus the coefficient error for each term of orders \(j,s\), including its Taylor coefficient, is bounded by
\[
         C_N^{1+j+s}(C_N M/L)^M.
\]
Indeed on a fixed smaller complex neighborhood away from the origin all its analytic factors together have sup norm at most \(C_N^{1+j+s}\); take derivatives by Cauchy and use the cutoff bounds. The order-zero estimate for the complement of the cutoff needs no differentiation at its inner zero region. Choose \(c_N\) sufficiently small and then \(\kappa\) sufficiently small. The sum of these errors is exponentially small in \(L\), uniformly in \(v,\omega,b\). This proves the replacement, with some positive rate depending on the choices. No global division by \(Y_1\) was used.

Assume (7) for one saturation parameter \(B\). Take \(\beta\) small enough with \(\beta N\le1\), \(C\beta D_N\) sufficiently small, and decrease \(\kappa\) so that \(J+S\le c\beta^2 L\). Use (S2) and integrate over either contour. The parts with \(j\ge2\) or \(j=1,\ s\ge1\) cost at most
\[
          C_7(A^2+A\beta D_N)(1+L)^{-d_0-1} W(Pv)^{-1},\qquad
                             P=\omega L .                             \tag{14}
\]
This follows by summing geometric series for small \(A\), with \(C_7\) independent of \(N,\beta,B,A\). For \(j=1,\ s=0\), only the chosen output frequency is tested, so each positive \(h\) contributes the further factor \(P^{-h}\) in (11). These terms together cost at most \(C_8 A P^{-1}(1+L)^{-d_0-1} W(Pv)^{-1}\) for \(L\ge N\) by (8) and the summable coefficient bounds. Thus only the harmonic part remains.

Specifically multiply (3) by the real cutoff, take coefficient \((L,0)\), and use the preceding estimates on its zero value. The two harmonic linear terms are the scalar \(-\omega/(8\pi^2 P)\) times the matrix with rows
\[
     \frac{1}{2\pi i}\int_{\gamma_i}
      \left(-\frac{H_2(0,0;b)}{H_1(0,0;b)^2},
                        \frac{1}{H_1(0,0;b)}\right)\,db
\]
acting on \(C(Pv)\). In fact \(\xi=0\) gives \(\theta=0\) exactly. At the initial direction, as \(N\to\infty\) these rows tend uniformly in \(\omega\) to
\[
                  \frac{1}{R_{i,1}}\left(-\frac{R_{i,2}}{R_{i,1}},1\right),
                  \qquad R_i=\partial_b Y_i
\]
at the corresponding roots, by uniform convergence on the contour and the residue formula for a common simple zero. They are independent by hypothesis. In a smaller fixed angular interval they therefore have a uniform inverse bound for all large \(N\), by continuity of the actual contour integrals and uniform smallness of the real tails. The support of \(F\) is chosen within this interval. The inverse bound can be fixed before the smallness choices below.

Choose \(A>0\) sufficiently small that (14)'s quadratic cost after inversion and multiplication by \((1+P)^{d_0} W(Pv)\) is at most \(A/8\). Choose \(N\) sufficiently large for all the estimates above and so that the unweighted supremum \((1+r)^{d_0}|C(p)|\) at \(r\ge N/8\) is below \(A/8\). Choose \(\beta\) sufficiently small as above so the other part of (14) costs at most \(A/8\), then the truncation and localization constants. For each large \(r\) choose an integer \(L\) with \(r=P=\omega L,\ 1\le\omega\le2\). The positive-\(h\) cost is at most \(A/8\) for sufficiently large \(r\). The localization errors are exponentially small with constants now fixed independently of \(\varepsilon,B\); since \(G_B\le C r\), we can take \(0\le\varepsilon\le\varepsilon_0\le\beta^2\) so that these errors after inversion and weighting also cost at most \(A/8\) at all sufficiently large \(r\). Outside the angular interval the weight is one. On the remaining bounded range decrease \(\varepsilon_0>0\) again so that the weighted supremum stays below \(A/2\) there, uniformly in \(B\).

We have improved the bound (7) to \(A/2\). At \(\varepsilon=0\) the strict starting bound holds. For each fixed \(B\) the weighted supremum is continuous in \(\varepsilon\) since \(G_B\le B\). It therefore stays below \(A\) up to \(\varepsilon_0\) for every \(B\). Let \(B\to\infty\); (7) and (8) now give exponential decay on a smaller angular interval of \(C\) and **all** the required \(C_{\rm src}\), uniformly in the unit multiplier class.

### 7. Continuation

Use (11) at the third transformed point, on compact \(b\)-neighborhoods in \(\Re b>0\). The third patch and its coefficient sizes were fixed before the estimates. For \(|\xi|\le c'\lambda\) with small \(c'>0\), the frequency direction stays in the interval of exponential decay. For \(|\xi|>c'\lambda\), the Gaussian gives exponential decay in \(\lambda+|\xi|\). All the integrals therefore converge holomorphically on a full complex neighborhood of \(a=z=0\), using synthesis \(e^{-\lambda a+i\xi z}\); the analytic coefficients are summable there. The remainder is holomorphic there already. Equality with the true fields on the open side follows from their representation for \(\Re a>0,\ z\) real and holomorphic uniqueness. Changing the lift only changes the sign of the singular kernel and analytic terms, so both lifts extend. Invert the analytic coordinates and Kelvin factors. As the third point was arbitrary subject to (1), this proves the statement.


