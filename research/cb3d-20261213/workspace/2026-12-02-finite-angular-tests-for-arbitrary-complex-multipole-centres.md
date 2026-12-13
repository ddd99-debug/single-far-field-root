# Finite angular measurements separating a physical plane-wave column from finitely many complex multipoles

Let \(D\) be any bounded smooth sound-soft obstacle in \(\mathbb R^3\) with connected exterior, with the original full-wall and connected-material hypotheses. Let \(F_{k,d}\) be its outgoing far-field column for the unit incident plane \(e^{ikd\cdot x}\). Fix an integer \(N\ge1\) and an integer \(m\ge0\). On the observation sphere consider all functions
\[
 h(\theta)=\sum_{j=1}^{N}p_j(\theta)e^{a_j\cdot\theta},
 \qquad a_j\in\mathbb C^3,\qquad \deg p_j\le m .                 \tag{1}
\]
The dot product in this note is bilinear. With \(a_j=-ik y_j\), this class includes the far-field patterns of at most \(N\) outgoing point multipoles of order at most \(m\), with arbitrary real or complex centres \(y_j\). Every centre and every complex coefficient in (1) is unrestricted. Centres may coincide. 

**Theorem.** Let \(I\subset(0,\infty)\) be a compact frequency interval.

1. There are an integer \(q\) and \(\epsilon>0\) such that, for every \(k\in I\), \(d,\theta_0\in S^2\), and every (1),
   \[
          \bigl\|j_{\theta_0}^{q}(F_{k,d}-h)\bigr\|\ge\epsilon .       \tag{2}
   \]
   The jet norm can be the sum of the norms of the covariant derivatives of orders \(0,\ldots,q\) for the round metric.
2. Given any nonempty open \(O\subset S^2\), there are \(J\) fixed functions \(\phi_1,\ldots,\phi_J\in C_c^\infty(O)\) and \(\epsilon_O>0\) such that, under the same quantifiers,
   \[
      \max_{1\le s\le J}\left|\int_O(F_{k,d}-h)\overline{\phi_s}\,dS\right|
                  \ge\epsilon_O.                                     \tag{3}
   \]
   In particular the ordinary \(L^2(O)\) distance is bounded below by a positive constant. The angular measurements use the single given incident column.

The constants and the measurements can depend on the obstacle, \(I,N,m\), and, in part 2, on the aperture. The conclusion concerns a fixed finite model complexity. It allows unlimited translations, complex displacements, near-collisions and large coefficients.

The input from the earlier project is the exact exclusion M31. For a genuine specified plane incident on a smooth CB body, \(F_{k,d}\) cannot equal a finite sum (1) of *any* finite degrees on \(S^2\). The original native request is \(2ce2e77cd60f\) and its correct return is \(d7f17dfc3b8e\). A second proof uses the functional theorem of Ax. The new steps below are the compactification of all complex centres, its converse on the complex sphere, and separation by finite angular measurements. [Exact exclusion and alternate proof](ax-complex-multipole-wall.md)

## Compact angular differential equations

Write
\[
       Q=\{z\in\mathbb C^3:z\cdot z=1\},\qquad
       K=\{(s,v)\in[0,1]\times\mathbb C^3:s^2+|v|^2=1\},
\]
where \(|v|\) is the Hermitian norm. A finite exponent \(a\) corresponds to \(s=(1+|a|^2)^{-1/2}\), \(v=sa\). A point with \(s=0\) records an escaping complex direction. For \(c\in\mathbb C^3\) put
\[
 X_c=(c\times z)\cdot\nabla,\qquad
 B_{\kappa,c}=sX_c-v\cdot(c\times z),\qquad \kappa=(s,v),
\]
and define
\[
 A_{\kappa,M,c}
    =B_{\kappa,c}\prod_{l=1}^{M}
            \bigl(B_{\kappa,c}^{\,2}+l^2s^2(c\cdot c)\bigr).         \tag{4}
\]
The vector field is tangent to \(Q\). The coefficients are polynomial in \(s,v,c,z\). For \(s>0\), conjugating (4) by \(e^{a\cdot z}\) gives \(s^{2M+1}X_c\prod_{l=1}^M(X_c^2+l^2c\cdot c)\). For real unit \(c\), every polynomial in \(z\) of degree at most \(M\) has angular frequencies between \(-M\) and \(M\) on every orbit of this rotation. Hence (4) kills \(e^{a\cdot z}p(z)\) if \(\deg p\le M\). Applied to any exponential with a different exponent and a polynomial coefficient of degree at most \(M\), it leaves that exponent fixed and increases the degree by at most \(2M+1\). Each of its first-order factors differentiates by a linear vector field or multiplies by a linear function. At \(s=0\), (4) is multiplication by \((-v\cdot(c\times z))^{2M+1}\).

Put \(M_0=m\) and \(M_{r+1}=3M_r+1\). For \(\boldsymbol\kappa=(\kappa_1,\ldots,\kappa_N)\in K^N\), a permutation \(\pi\), and a real unit \(c\), set
\[
 L_{\boldsymbol\kappa,c,\pi}
   = A_{\kappa_{\pi(N)},M_{N-1},c}\cdots
     A_{\kappa_{\pi(1)},M_0,c}.                                     \tag{5}
\]
For every (1), its actual finite parameter tuple annihilates \(h\) by (5) in every order \(\pi\) and for every axis \(c\). The first applied factor kills its assigned summand, and each remaining coefficient fits the next degree bound.

**Converse.** Suppose \(F\) is holomorphic on the whole affine quadric \(Q\). If some fixed tuple in \(K^N\) satisfies \(L_{\boldsymbol\kappa,c,\pi}F=0\) on \(S^2\) for every real unit \(c\) and every \(\pi\), then
\[
              F(z)=\sum_{j=1}^{r}P_j(z)e^{b_j\cdot z}
                    \quad\hbox{on }Q                                 \tag{6}
\]
with polynomials \(P_j\), where \(b_j\) are among the finite exponents in the tuple. When it has no finite exponent, \(F=0\).

Choose an ordering with all finite parameters applied first. The remaining factors multiply by powers of \(v\cdot(c\times z)\). For an open dense set of real axes, none of these linear functions vanishes identically on the sphere. Consequently the finite product of differential operators, denoted \(L_c^\circ\), kills \(F\). This also gives \(F=0\) when all parameters are at infinity. Each factor in the finite product is homogeneous of degree \(2M+1\) in \(c\). It follows by polynomial identity that \(L_c^\circ F=0\) for every \(c\in\mathbb C^3\). First use homogeneity to pass from an open subset of the real sphere to a real open cone, and then complexify the polynomial. The holomorphic identity also holds on \(Q\), since \(S^2\) is a maximally totally real submanifold and \(Q\) is connected.

Fix a complex affine line contained in \(Q\), with parametrization \(z=z_0+tw\), \(w\ne0\). Necessarily \(w\cdot w=w\cdot z_0=0\). The constant vector \(w\times z_0\) is a nonzero multiple of \(w\). Indeed it is perpendicular to both vectors, and the common bilinear perpendicular is the line spanned by \(w\). Thus \(X_w\) on this line is a nonzero constant multiple of \(d/dt\). For \(c=w\), all the terms \(c\cdot c\) of (4) vanish. Restricted to the line, the finite-parameter equations take the constant-coefficient form
\[
        \prod_{j=1}^{r}\bigl(\partial_t-b_j\cdot w\bigr)^{n_j}
              F(z_0+tw)=0.                                           \tag{7}
\]
Here equal finite exponents are combined and \(n_j\) is the sum of the corresponding positive factor orders. A constant multiple of the operator has been divided out. Each complex line on \(Q\) satisfies (7), in both rulings.

## The two rulings recover polynomial coefficients

The projective closure \(\overline Q=\{Z\cdot Z=Z_0^2\}\) is a smooth projective quadric. The rank-one matrix
\[
 \begin{pmatrix}Z_0+Z_3&Z_1+iZ_2\\ Z_1-iZ_2&Z_0-Z_3\end{pmatrix}
\]
identifies it with \(\mathbb P^1\times\mathbb P^1\). The infinity section \(Z_0=0\) is a smooth conic of bidegree \((1,1)\). In either ruling it meets each projective line once. The directions of all affine lines in this family are therefore parametrized, bijectively, by the projective null conic \(\{[w]:w\cdot w=0\}\).

In one ruling all but finitely many lines have pairwise distinct \(b_j\cdot w\). A nonzero difference \(b_j-b_l\) gives a hyperplane meeting the null conic in finitely many points. Write \(u\in\mathbb P^1\) for the ruling parameter. Near any \(u_0\), choose a rational local affine coordinate \(t\) on its fibres, with \(z=a(u)+t w(u)\), where \(a,w\) are holomorphic in \(u\) and \(w\ne0\). For example, if \(v\) is the other projective coordinate and infinity is \(v=I(u)\), take \(t=1/(v-I(u))\) in a chart where \(I(u)\) is finite. Changing the \(v\) chart gives such coordinates at all \(u_0\). The transition of two fibre coordinates is affine in \(t\) with rational functions of \(u\) as coefficients.

For a nonexceptional \(u\), (7) has a unique expansion
\[
 F(a(u)+tw(u)) =
     \sum_{j=1}^{r}e^{b_j\cdot(a(u)+tw(u))}
                       \sum_{h=0}^{n_j-1}g_{jh}(u)t^h .              \tag{8}
\]
The coefficients are holomorphic on the nonexceptional part of the chart and meromorphic at exceptional \(u\). To see this, prescribe the first \(\sum n_j\) derivatives of \(F(a(u)+tw(u))\) at \(t=0\), starting at order zero. They are holomorphic in \(u\). The coefficient matrix is a confluent Vandermonde matrix with column factors \(e^{b_j\cdot a(u)}\) and has nonzero determinant whenever the slopes are distinct. Its holomorphic determinant has at worst a finite-order zero at each exceptional point. Cramer's rule proves the assertion.

Uniqueness in (8) identifies the polynomial coefficient of each exponential on chart overlaps. Starting in one rational fibre chart outside finitely many base points, its coefficients \(g_{jh}\) extend meromorphically across those points by the local formulas just proved and the rational affine transitions. A meromorphic function on \(\mathbb P^1\) is rational. This gives rational functions \(R_j^+\) on \(Q\), with poles in the affine surface confined to finitely many exceptional lines of this ruling, and \(F=\sum_j R_j^+e^{b_j\cdot z}\) where those coefficients are regular. The other ruling gives \(R_j^-\) with poles confined to finitely many lines of that other family.

Distinct \(e^{b_j\cdot z}\) are linearly independent over \(\mathbb C(Q)\). Restrict a rational-coefficient relation to a generic line of the first family, where all slopes are distinct and no coefficient has a pole identically along the line. After clearing denominators on the line, polynomials times univariate exponentials of distinct slopes are linearly independent. Indeed, applying sufficiently high powers of all operators \(\partial_t-\lambda\) except the one for a chosen slope leaves its highest polynomial coefficient multiplied by a nonzero constant. Varying the generic line proves rational independence on \(Q\).

It follows that \(R_j^+=R_j^-\). No line from the first family is also a line of the second family. Thus the common rational coefficient has no pole on any irreducible divisor of the affine surface. The smooth affine quadric has a Noetherian normal coordinate ring. The intersection of its height-one localizations is the coordinate ring itself. Each \(R_j\) consequently has a polynomial representative on \(Q\). This proves (6). [Algebraic Hartogs theorem, Stacks Project, Lemma 10.157.6](https://stacks.math.columbia.edu/tag/031T)

## Separation of one physical column by finite measurements

The usual far-field boundary integral against \(e^{-ikz\cdot y}\) gives a holomorphic function of \(z\) on all of \(\mathbb C^3\) for every smooth physical obstacle. Its restriction to \(Q\) supplies the \(F\) used above. Angular derivatives of each finite order on \(S^2\) vary continuously in \((k,d)\) on the stated compact set. This follows also from the invertible combined-field integral equation at real \(k>0\), its continuous dependence on the parameters, and differentiation of the smooth far-field kernel. By M31 the converse (6) cannot hold for \(F_{k,d}\).

For every compactified parameter tuple there is therefore a real unit axis \(c\) and a permutation \(\pi\) for which \(L_{\boldsymbol\kappa,c,\pi}F_{k,d}\) is a nonzero real-analytic function on \(S^2\). At any specified receiver \(\theta_0\), some coordinate derivative of finite order of this function is nonzero. Fix this axis, permutation, coordinate chart and derivative. The resulting scalar evaluation stays bounded away from zero in a neighborhood of \((\boldsymbol\kappa,k,d,\theta_0)\). Every model with actual parameter tuple in this neighborhood gives zero under the corresponding evaluation with its own tuple. The coefficients of the evaluation as a linear functional on the receiver jet are bounded on a smaller chart neighborhood, uniformly in the compactified tuple, by (4)–(5). The compactness of \(K^N\times I\times S^2\times S^2\) gives finitely many such neighborhoods, a maximum jet order, and a positive lower bound. Equivalence with the stated covariant norms on finitely many smaller charts proves (2).

For (3), fix \(O\). For every \((\boldsymbol\kappa,k,d)\) choose an axis and an order as above. The resulting nonzero analytic function has nonzero pairing with some \(\phi\in C_c^\infty(O)\). This pairing is bounded away from zero on a neighborhood. The associated parameter-dependent tests \(L_{\boldsymbol\kappa',c,\pi}^{*}\phi\) range in a *fixed finite-dimensional* subspace of \(C_c^\infty(O)\). Indeed the coefficients of (5) and of its formal adjoint are polynomial in the compact parameter coordinates and their conjugates, with fixed orders and degrees, so the coefficients in the finite expansion in smooth test functions are uniformly bounded. For a model with actual tuple \(\boldsymbol\kappa'\), its pairing with this adjoint test is zero. Thus at least one member of a fixed basis of tests has its pairing with \(F_{k,d}-h\) bounded away from zero on this neighborhood. A finite cover of \(K^N\times I\times S^2\) completes the proof of (3).

For any fixed nested matching pair the common physical column must satisfy these same finite-measurement gaps. The proof does not produce a finite complex-multipole representation from an arbitrary second zero wall. The unrestricted sound-soft uniqueness problem remains **OPEN / NOT_LEAN_FORMALIZED**.
