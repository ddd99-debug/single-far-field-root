# Proposition 423. What the two section tests can distinguish about incidence

## statement

For a single smooth solid as in the problem, allow for this test an incoming Herglotz integral with arbitrary distribution on the sphere, and suppose its outgoing correction has nonzero pattern. Fix a direction \(n\) and write \(D=\partial_n\). On every product box in the own open exterior, the columns \(U,DU,\ldots,D^N U\) on transverse sections are complex linearly independent except at a discrete set of heights in the box. If the field is nonstanding (its real quadratures are independent), the four columns \(U,\bar U,DU,D\bar U\) have this same property for every direction.

More generally fix \(N\). If the two lists through order \(N\) fail this property, there are nonzero univariate polynomials \(A,B\) of degree at most \(N\), coprime, such that
\[
      A(ik\theta\cdot n)F(\theta)+
      B(ik\theta\cdot n)\overline{F(-\theta)}=0\quad(\theta\in S^2).
\]
The field \(A(D)U+B(D)\bar U\) then satisfies a nonzero constant-coefficient ordinary differential equation in the \(n\) direction of order at most \(2(N-\max(\deg A,\deg B))\), allowing the zero field with an equation of order zero. In particular failure for any finite list of the two sequences implies a constant-coefficient relation of some finite order between them.

Consequently (420.1) and both infinite indices in Proposition 422 hold for any matched nonstanding field of this enlarged class with nonzero scattering, using the same common incident field in place of \(p\) in the subtraction defining \(V_D\). In particular the two complete spheres in Proposition 421 pass both tests. This is a limitation on a possible inference about the atom.

## proof

As in Proposition 420, failure of independence off a discrete set forces all the transverse derivative determinants to vanish identically on the whole connected fluid. Thus dependencies occur on every high plane above the body, with coefficients so far allowed to depend on height. At transverse frequencies \(|\eta|>k\), put \(\tau=(|\eta|^2-k^2)^{1/2}\). The incident distribution, even after differentiation, projects into the closed disk. The transverse Fourier transforms of \(U,\bar U\) in the open complement are
\[
 \frac{e^{-\tau t}}{2\tau}
 \left(F((\eta+i\tau n)/k),\ 
        \overline{F((-\eta+i\tau n)/k)}\right).
\]
This follows by the decaying one-dimensional kernel of the transverse Fourier equation for the compact surface source. Each application of \(D\) multiplies by \(-\tau\). Neither amplitude vanishes on any open set there, since the complex sphere has local holomorphic coordinates given by its transverse coordinates at these points. The real transverse parameters form a uniqueness set, and the complex sphere is connected. This proves the single-list assertion.

For the two lists any relation at any high plane gives a polynomial pair of degree at most \(N\). The displayed Fourier formula forces the stated relation on the real sphere by holomorphic identity on the complex sphere, interpreting the conjugate as \(\overline{F(-\bar\theta)}\). Divide out a greatest common divisor and take one resulting pair \(A,B\). Every other relation at every high plane is a polynomial multiple: cross multiplication on an open set makes the polynomial determinant zero and the primitive pair is coprime. Set \(L=A(D)U+B(D)\bar U\), \(l=N-\max(\deg A,\deg B)\). Thus \(L,\ldots,D^l L\) are dependent at each high plane.

Here are details converting this to a constant-coefficient equation. If \(L\) is nonzero, choose maximal rank \(q\le l\) of these columns as functions of the transverse variables on high planes. Choose \(q\) columns and \(q\) transverse evaluation points making a nonsingular minor. On a height interval the same minor remains nonsingular. A remaining column is an analytic combination of the selected ones by these evaluations. This gives a nonzero scalar ODE of order at most \(l\), with height-dependent coefficients, satisfied there for every transverse point. Shrink the interval away from zeros of the leading coefficient. The span of all functions of height so obtained has dimension at most \(l\). It is closed under the second derivative, since \(D^2 L=-(k^2+\Delta_\perp)L\) and transverse difference quotients stay in this finite-dimensional closed space in the smooth topology. The characteristic polynomial of this endomorphism therefore gives the claimed constant-coefficient equation. Analytic identity extends it throughout the own fluid.

For the four columns take \(N=1\) and suppose dependence persists. If the primitive pair has maximum degree one, \(A(D)U+B(D)\bar U=0\) throughout the exterior. A nontrivial real or imaginary part gives
\(\Re(aU+bDU)=0\) with \(b\ne0\). At the wall this forces \(\partial_\nu\Re(bU)=0\) on a patch with \(n\cdot\nu\ne0\). Vanishing Dirichlet and Neumann traces imply vanishing on the whole own fluid (extend by zero through the patch and use the homogeneous equation). This contradicts nonstanding.

In the remaining case \(A,B\) are constant, \(L\ne0\) by independence, and \(L(\cdot,t)\) separates as \(g(y)h(t)\) on a high open strip by the preceding one-dimensional span argument. In particular \(h''=\lambda h\) with constant \(\lambda\), and the factorization holds on the full upper half-space, with \(h\) extended by the ODE. Let \(t_*\) be the highest wall height. At any maximizing point the wall is locally a graph \(t=H(y)\), with the points immediately above it connected vertically to the high half-space after shrinking the neighborhood. The factorization holds on these rays by analyticity. Since \(g\) is analytic and nonzero on a dense subset, the zero boundary trace gives \(h(H(y))=0\) on the graph by continuity. Its connected height image is discrete, hence constant. The nonempty set of maximizers would be open and closed on the connected wall, which cannot be contained in a plane. This proves four-column independence.

The section proofs need only these two independence assertions and a nonzero common outgoing pattern. In Proposition 422 the subtraction still leaves the same decay on transverse planes, and the common incident distribution cancels out of the difference. Proposition 421 has independent quadratures, nonzero radiation, and two complete walls, so gives the asserted failure test.
