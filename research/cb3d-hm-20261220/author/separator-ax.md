# The finite real-center limit used by the cut proof

Author dependency check of R132 (original in the frozen inputs). We need only **real** centers and the ordinary positive square roots at real points. The proof below also supplies the differential-algebra step of that argument in this setting. The general differential theorem is James Ax, [On Schanuel's conjectures](https://annals.math.princeton.edu/1971/93-2/p03), Annals of Mathematics 93 (1971), 252–268. The discussion of differential forms in [Marker's notes](https://homepages.math.uic.edu/~marker/msri/ax.pdf) concerns the same method. We include the several-variable rank argument, since a single-derivation lower bound alone would fall short by one here.

## A field calculation

Let $f_1,\ldots,f_n$ be holomorphic germs in two variables, rationally independent modulo constants, and $E_j=e^{f_j}$. If their derivatives have rank two, the field $L=\mathbb C(f_j,E_j:1\le j\le n)$ has transcendence degree at least $n+2$. Indeed use algebraic differentials over $\mathbb C$ in $L$. Their space has dimension equal to the transcendence degree, since a transcendence basis gives a differential basis by separability. The two partial derivatives act on these differentials with values in the ambient field of meromorphic germs, with rank two after scalar extension. The closed forms
$$
                       \alpha_j=df_j-dE_j/E_j
$$
are killed by both derivatives. We claim they are linearly independent over $L$.

For a shortest dependence normalize one coefficient to one and exterior-differentiate the dependence. Contract with either partial derivative. Since the $\alpha_j$ are killed, one gets a relation among the remaining forms with coefficients the corresponding derivatives of the original coefficients. The remaining forms stay independent on scalar extension. Thus every coefficient has zero partial derivatives and is a complex constant $c_j$. This gives an exact differential equal to $\sum c_j\,dE_j/E_j$.

Take a basis over $\mathbb Q$ of the span of the $c_j$ and write the coefficient rows in that basis, clearing common denominators. Take any nonzero integer row $(r_j)$. The element $t=\prod E_j^{r_j}$ is nonconstant by rational independence of the $f_j$ modulo constants. Extend $t$ to a transcendence basis $t,t_2,\ldots,t_b$ of $L$. Take the field trace of the exact differential identity down to $K=\mathbb C(t,t_2,\ldots,t_b)$, using the derivative with respect to $t$ fixing all other basis elements. Trace takes a derivative to the derivative of the trace, and a logarithmic derivative to that of the field norm, by summing separable embeddings. The rational derivative has zero residue at $t=0$. Thus
$$
                 \sum c_j\,{\rm ord}_{t=0}\operatorname{Norm}_{L/K} E_j=0 .
$$
The orders are integers. Extracting the row $r$ gives zero order for the norm of $t$, whose norm is $t^{[L:K]}$. This contradiction proves independence and the rank assertion.

## No real zero surface

Rotate and divide by the fixed nonzero phase. Write the field as
$$
                 H=e^{iz}+\sum_a A_a(X,R_a)e^{iR_a},
     \qquad R_a^2=(X-a)\cdot(X-a).
$$
Each $A_a$ is rational in coordinates and the root, decaying as $O(1/|X|)$ at real infinity by differentiation of the outgoing fundamental solution. Also the finite spherical Hankel expansions used in separator-sign.md have this form by the terminating formula of throat.md. Combine equal centers and discard zero terms.

If there were a smooth zero patch off the centers some point has nonzero gradient by Cauchy uniqueness and the behavior at infinity. The local complex zero surface at that point has dimension two. Both $H$ and $H^\sharp(X)=\overline{H(\bar X)}$ vanish on that surface, because the real patch has a totally real tangent plane of real dimension two there. Equivalently the first nonvanishing holomorphic Taylor term would have to vanish on that entire real tangent plane. Work in the germs on this surface.

If the coordinates remain algebraically independent, adjoining the $R_a$ to the coordinate field gives a multiquadratic extension, since the distinct translated rank-three quadratics are irreducible and their distinct divisor orders certify independent square classes. Hence the phases $ix,iy,iz,iR_a$ are rationally independent modulo constants. For $n$ such phases the preceding calculation gives degree at least $n+2$. Yet over the root field the exponentials satisfy two independent equations. Indeed eliminate $e^{iz}$ between the two zero relations. With $X_a=e^{iR_a}$ we get
$$
           \left(\sum A_a X_a\right)
           \left(\sum A_a^\sharp X_a^{-1}\right)=1 .
$$
This Laurent relation is nontrivial by the cross monomials for distinct centers, or the decay of the coefficients in the one-term case. Thus at most $n-2$ transcendences are added to the three of the root field. This contradicts the lower bound.

Otherwise the coordinate field and its root extension have transcendence degree two by differential rank. Take a rational basis of the phases modulo constants from the same list and divide the basis elements by a common positive integer so each initial phase is an integral combination plus a constant. The basis still has rank two. Its exponentials are algebraically independent over the root field by the proved lower bound. Consequently the plane monomial in $H$ has to share its phase modulo constants with some $iR_a$, so $R_a-z=c$ on the real patch. Since $a$ is real, $c$ is real. If $c+a_z=0$ the patch is confined to a line. Otherwise squaring gives a paraboloid graph in $z$ over the horizontal plane. On that connected real paraboloid with the finitely many centers removed, the real analytic field vanishes everywhere by continuation. Its decay relative to the unit plane at infinity rules this out. This proves exactly the no-patch input used in (B3).
