# N101. Every slicing plane in a true strict shell, including the axial slicing direction

Use the original $U=U_A=p+s$ in the genuine inner exterior. Suppose it vanishes on the complete outer wall, as it would at a match. The relevant earlier results are 68-SL1–7 and 69-AP8, reproduced in parallel68.txt. The following argument uses strict containment and pure outgoing behavior on the same plane. It does not remove exceptional directions for arbitrary private components.

Let $\Pi$ be **any** affine plane meeting $B$ in its open material. There is a straight half-line in $\Pi$ whose initial open segment is in $\Omega$, which stays entirely outside $\bar A$, and which meets the outer wall. If $d$ is not normal to $\Pi$, take the unit direction $e$ of the ray such that $d\cdot e$ is irrational. For any allowed direction, take a supporting maximum of $e\cdot x$ on the closure of the planar open slice $B\cap\Pi$. It is a boundary point of B. The maximum is strictly above the supremum on $\bar A\cap\Pi$ if the latter is nonempty, by the clearance. Start from a point in $B\cap\Pi$ close enough to the maximum and use this direction. The ray avoids $\bar A$ and must exit $B$. No transverse intersection is required.

On **every** initial interval of this ray the functions
\[
                       s^j\bar s^l,\qquad j,l\ge0
\]
are linearly independent. If $d$ is not normal to the plane, even $p^n s^j\bar s^l$ for all $n\in\mathbb Z$, $j,l\ge0$ are linearly independent with the indicated irrational choice. Indeed continue any finite identity along the ray by real analyticity. At infinity on $x=x_0+Re$, the actual outgoing layer gives
\[
             s(x)=e^{ikR} R^{-m}(c+O(1/R)),\qquad c\ne0,\quad m\ge1 .
\]
This follows by the convergent analytic expansion in $1/R$ of the compact kernel after removing $e^{ikR}$. All coefficients cannot vanish since $s=-p$ at the exit point. Select the smallest $j+l$ in the putative identity. After multiplying by $R^{m(j+l)}$ with this minimum, the leading trigonometric sum tends to zero. Its frequencies $k(j-l+n\,d\cdot e)$ are all distinct among the retained terms (use only $n=0$ for a normal plane). Long averages against each opposite frequency give zero for every retained coefficient, impossible.

On a plane normal to $d$ the constant $p$ is just a translation in this polynomial algebra. Otherwise the change $s=U-p$ is a polynomial automorphism over the Laurent algebra in $p$. Thus in all cases the monomials $U^j\bar U^l$ are independent on the slice. In particular
\[
  \int_{\Pi\cap\Omega}\binom{\Re U}{\Im U}
                    (\Re U,\Im U)\,dS
\]
is positive definite, since a real linear dependence almost everywhere would be pointwise on the open slice. With the zero extension the matrix is continuous in the plane parameters by compact support and continuity, so the lower bound is uniform on compact sets of planes meeting the open material of B. The same holds for each fixed finite Gram of these monomials of positive degree. The proof treats a vanishing far coefficient along a whole latitude without assuming a nonvanishing monopole term. The carrier at axial height is constant and cannot give extra Laurent rank there.

This also supplies the rank hypothesis of 68-SL2 at all interior heights in any fixed direction. For clarity, the slice columns $X$ of the two zero-extended real quadratures obey $X^*X'=M'/2$ for $M=X^*X$, by testing the eigen-equations against each other with a height cutoff and using compact support. The same tests give $M''=2X'^*X'+2(\nabla_\perp X)^*\nabla_\perp X-2k^2M$. Thus one can solve $P'=PM^{-1}M'/2$ with $P^TP=M$ initially and hence throughout the open interval; $Z=XP^{-1}$ has $Z^*Z=I,Z^*Z'=0$. The true two-column equation is $P''=(V-k^2I)P$ with $V=Z'^*Z'+(\nabla_\perp Z)^*\nabla_\perp Z$. The entire interval is used; inversion at the extreme endpoints is neither assumed nor needed.

### A limitation of low spectral cost arguments

On an axial horizontal slice the ray can be a meridian ray going radially out. Fix a closed subinterval $J$ of its initial shell interval, at positive radius. The polynomials in $U,\bar U$ of positive degree at most $n$ have dimension $N=(n+1)(n+2)/2-1$ there. By imposing orthogonality to the first $N-1$ ordinary Neumann interval modes, some nonzero such polynomial has ratio $\int_J |f'|^2/\int_J|f|^2\ge \pi^2(N-1)^2/|J|^2$. With radial weight the additional factor $\min_J\rho/\max_J\rho$ suffices. In the full meridian choose a fixed small positive-radius rectangle inside the shell. All $p^a U^j\bar U^l$ with $0\le a\le n,\ 1\le j+l\le n$ are independent there by connected analytic uniqueness in the exterior and the tilted ray argument above. Their dimension is of order $n^3$. The Neumann box modes by separation of variables have count at most $C(1+\Lambda)$ below squared frequency $\Lambda$. Hence some combination has weighted meridian Rayleigh quotient at least $c n^3$ on that rectangle. There is no quadratic uniform spectral-cost bound for these spaces. They are not a growing space of eigenfunctions.

The pure-end expansion used above need not hold for an added angular density. For a forward compact-belt smooth correction as in R998, horizontal rays miss both stationary incident directions at the equator, so the correction is rapidly decreasing there by angular integration by parts. Where the outgoing part has a nonzero jet the same rank argument works. Thus full slice rank is not a purity test and has no proven inconsistency with the second wall.
