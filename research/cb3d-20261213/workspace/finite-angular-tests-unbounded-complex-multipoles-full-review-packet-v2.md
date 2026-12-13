# Finite angular measurements separating a physical plane-wave column from finitely many complex multipoles

## Statement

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

The input from the earlier project is the exact exclusion M31. For a genuine specified plane incident on a smooth CB body, \(F_{k,d}\) cannot equal a finite sum (1) of *any* finite degrees on \(S^2\). The original native request is \(2ce235a2146b6cc781e84c697634fffd47ee6c87\) and its correct return is \(d7f17dfc3b8e\). A second proof uses the functional theorem of Ax. The new steps below are the compactification of all complex centres, its converse on the complex sphere, and separation by finite angular measurements. [Exact exclusion and alternate proof](ax-complex-multipole-wall.md)

## Proof

### Compact angular differential equations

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


### Frozen prior no-exact-multipoles proof

# A fixed unit plane and finitely many real or complex point multipoles have no smooth real zero surface

## Statement

Fix \(k>0\), \(d\in S^2\) real and \(p(x)=e^{ikd\cdot x}\). Choose any finitely many centers \(a_j\in\mathbb C^3\), arbitrary finite orders and complex constant multipole coefficients. Let \(s\) be the sum of those source derivatives of \(e^{ikR_j}/(4\pi R_j)\), \(R_j^2=(x-a_j)\cdot(x-a_j)\), with any locally consistent analytic determination of each root on a real open set away from the characteristic sets. Then \(p+s\) cannot vanish on a nonempty smooth embedded real surface patch there. Multipoles at a single center use the same determination.

Consequently the full complex far field of any original smooth connected sound-soft CB material at this unit plane cannot be of the form
\[
             F(\theta)=\sum_{j=1}^{J} P_j(\theta)e^{-ik\theta\cdot a_j},
        \qquad \theta\in S^2 ,
\]
for finite \(J\), arbitrary complex centers and complex polynomials \(P_j\). There is no condition on material topology or on whether the associated complex-source branch disks intersect the material. This distinguishes exact representation from approximation.

The external theorem used below is the proved functional Ax–Schanuel theorem for exponentiation in power-series germs. If \(f_1,\ldots,f_n\) in complex meromorphic germs of \(m\) variables (holomorphic here) are \(\mathbb Q\)-linearly independent modulo constants, then the transcendence degree over \(\mathbb C\) of the field generated by them and their exponentials is at least \(n+\operatorname{rank}(\partial f_i/\partial t_j)\). This is the differential theorem of James Ax, *On Schanuel's conjectures*, Ann. Math. 93 (1971), 252–268, https://annals.math.princeton.edu/1971/93-2/p03 .

## Proof

Combine like centers, discarding identically zero sums. A multipole sum at one center has the form \(A_j(x,R_j)e^{ikR_j}\) with \(A_j\) rational in the coordinates and its root, by finite differentiation. On any real ray to infinity, on either branch and away from its initial discriminant points, \(A_j=O(1/|x|)\). Indeed \(|R_j|\asymp|x|\) with bounded imaginary part, its first source derivatives are bounded, and order-\(q\) source derivatives of \(R_j\) for \(q\ge2\) are \(O(|x|^{1-q})\). Derivatives of the kernel then retain the denominator decay. These bounds hold uniformly for large real \(x\) in all directions.

The real discriminant of a real center is a point. For a nonreal center \(a=a_0+i v\) it is the circle \(|x-a_0|=|v|,\ (x-a_0)\cdot v=0\). Finitely many such sets leave the real space path connected; inside any connected open set polygonal paths can be perturbed off a finite family of points and curves, for instance by transversality. The germ \(h=p+s\) cannot be identically zero on any real ball: analytic continuation along a discriminant-free real path to distant real points would preserve this identity, while every continued physical-space branch of \(s\) is \(O(1/|x|)\) there and \(|p|=1\).

Suppose there is a smooth zero patch. Locally \(h\) is analytic and solves Helmholtz. Its gradient cannot vanish on the whole patch: zero extension of the solution from one side of a smaller patch, if its trace and conormal are both zero, solves Helmholtz distributionally across it and would vanish by elliptic analyticity. Choose a regular point and its smooth complex hypersurface germ \(V=\{h=0\}\). The real patch is maximally totally real on \(V\) since two real independent tangent vectors in real three-space are complex independent. Thus \(h^\sharp(z)=\overline{h(\bar z)}\) vanishes identically on \(V\) as well. Uniqueness here holds even for a smooth patch: a first nonzero homogeneous Taylor term on the complex surface could not vanish on the entire totally real tangent plane, whereas vanishing of the function on the smooth patch forces precisely that. Work in holomorphic coordinates on \(V\), of complex dimension two.

**If the coordinate restrictions on \(V\) are algebraically independent.** Complete \(d\) to a real orthonormal basis and write \(t=d\cdot z,\ b_1,b_2\) for its coordinates. Index by the distinct centers appearing either in \(s\) or its reflected conjugate; choose one square root for each near the regular point. Use the physical choice for centers occurring in \(s\); the choice needed for its conjugate is the chosen one times a sign. Put
\[
 K=\mathbb C(b_1,b_2,t)(R_a:\text{all these centers }a).
\]
The restriction of this multiquadratic function field to \(V\) has transcendence degree three and preserves its algebraic relations: the coordinates are algebraically independent, and the distinct quadratics \(Q_a=(z-a)\cdot(z-a)\) have independent square classes in their rational function field. Indeed they are irreducible (translated quadratic of rank three), pairwise nonassociate, and the divisor valuation at \(Q_a\) detects its own odd exponent. Thus the standard multiquadratic basis makes the distinct individual roots independent over the rational field and independent of the basis element 1. This applies to any fixed signs of the root determinations.

The phases \(ikt,ik b_1,ik b_2,ikR_a\) are consequently \(\mathbb Q\)-independent modulo constants on \(V\). Their differential rank is two since they include all three coordinate functions of the embedding. Denote their number by \(n\). Ax's theorem gives transcendence degree at least \(n+2\) for these phases and their exponentials. In contrast the two vanishing identities yield two independent Laurent polynomial equations over \(K\). To check independence write \(X_0\) for the exponential of \(ikt\), \(X_a\) for that of \(ikR_a\), and include the two transverse exponential variables freely. The equations are
\[
     X_0+L=0,\qquad X_0^{-1}+M=0,\qquad
     L=\sum A_a X_a,\quad M=\sum B_a X_a^{\epsilon_a},\quad
     \epsilon_a\in\{1,-1\}.
\]
Here signs and rational coefficients reflect all conjugate branches. In the remaining Laurent variables \(LM-1\) is not the zero polynomial. If \(L\) has at least two terms at distinct centers it is not a Laurent unit. With one term the product can identically be one only if the conjugate center is the same real center, the exponent cancels and \(A_aB_a=1\) in the function field. That coefficient equality is impossible by the decay bounds for both rational amplitudes on either real-infinity branch. If there are no terms, \(h=p\) has no zero. The case of repeated centers has already been combined with a consistent branch. Thus \(X_0=-L\) and the remaining \(n-1\) variables satisfy the nonzero equation \(LM-1=0\); their field has transcendence degree at most \(n-2\) over \(K\). The total is at most \(3+n-2=n+1\), contradicting Ax's bound.

**If \(V\) is contained in an algebraic hypersurface.** Its coordinate field now has transcendence degree two, since \(V\) is a complex surface of rank two. Its Zariski closure is an irreducible hypersurface with polynomial \(P\). Adjoining the roots gives an algebraic extension \(K\) of that field. On \(V\) any list of the phases \(ikt,ikR_a\), augmented by \(ik b_1,ik b_2\), may now have rational relations modulo constants. Choose a rational basis of their span modulo constants and divide the basis elements by a common positive integer so that all original phases are integer linear combinations of the resulting \(n'\) phases plus constants. Their differentials still have rank two, since the coordinates are included. These basis phases belong to \(K\). Ax gives transcendence degree at least \(n'+2\) for them and their exponentials. Since \(\operatorname{trdeg}_{\mathbb C}K=2\), those exponentials are algebraically independent over \(K\). In particular terms in the relation \(h=0\) can cancel the plane monomial only if their phase differs from \(ikt\) by a constant; all other Laurent monomials are independent over \(K\). Vanishing coefficients on \(V\) give no cancellation.

Some center \(a\) with nonzero restricted amplitude therefore satisfies \(R_a=t+c\) on \(V\), \(c\in\mathbb C\). Its squared equation is
\[
       b\cdot b-2a_\perp\cdot b+a\cdot a-c^2-2(a_d+c)t=0 ,
       \qquad a_d=d\cdot a .
\]
If \(a_d+c=0\), the equation is \((b-a_\perp)\cdot(b-a_\perp)=0\), a pair of complex isotropic linear factors. Each has real locus of dimension at most one, inconsistent with the original real surface patch. Otherwise the displayed polynomial defines an irreducible graph in \(t\), hence it is \(P\) up to scale. Its coefficient of \(b_1^2\) fixes that scale. Its coefficients are real because \(P\) and its conjugate both contain the real patch and thus coincide up to scale (or by uniqueness on the same totally real patch). They determine \(a_\perp\), \(B=a_d+c\ne0\), and \(a_d\) uniquely, since the constant term is \(a_\perp\cdot a_\perp+B(2a_d-B)\). In particular \(a,c\) are real and no second distinct center could give the same plane monomial.

On that paraboloid only the term \(A_a(z,t+c)e^{ik(t+c)}\) can cancel the incident exponential. Its coefficient equation is \(A_a(z,t+c)e^{ikc}=-1\) identically on the algebraic graph, by the independence just proved and rationality of this particular coefficient. Let real \(b\) go to infinity on its real paraboloid, so \(|z|\to\infty\) and \(R_a=t+c\) is one of the two genuine real root choices there. The rational amplitude tends to zero by the multipole estimate, contradicting the coefficient equation. Both alternatives for \(V\) are exhausted.

Finally, every polynomial factor \(P_j(\theta)\) multiplying \(e^{-ik\theta\cdot a_j}\) is exactly the far-field pattern of a finite constant-coefficient combination of source derivatives of the point kernel on the outgoing branch chosen near real infinity. It follows by differentiating the real-infinity expansion (or its analytic extension in the source variable), with factors \(-ik\theta_i\); all normalizing constants of the stated FF convention are absorbed in the coefficients. A true obstacle giving that far field would agree in its distant exterior with this potential by Rellich. Choose a point of its smooth boundary outside the finite real discriminant set, and an approach path in its own connected exterior avoiding that set to a small one-sided wall chart. Transport the determinations from infinity along the path and into the chart. Analytic uniqueness equates their sum there to the physical scattered wave on the exterior side, with continuity to the wall. This produces exactly the forbidden smooth real patch for \(p+s\).
