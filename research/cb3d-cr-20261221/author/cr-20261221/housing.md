# An obstruction from the full half of the envelope

## Statement and proof

Use the single-room setup, $p=e^{iz}$, frequency one, $M$ reversing $x$ and $J$ reversing $y$. The bounded housing
$$
 D=O\cap\{x<0\}
$$
depends only on the envelope. Use Dirichlet gradient energy on $H^1_0(D)$, with eigenvalues counted with multiplicity by the minimax principle. When $JO=O$ write $\lambda_j^+(D)$ for the eigenvalues restricted to real $J$-even functions. Suppose $D$ is connected. A necessary test for *any* matching completion is
$$
 \lambda_3(D)<1,\qquad
             \lambda_3^+(D)<1\quad\text{if } JO=O .
 \tag{HOU1}
$$
The second condition makes no symmetry assumption on the buried face or on $A$. It applies even if the comparison between $A$ and $JA$ creates hidden common fluid.

Indeed $Q$ is contained in $D$ and omits a nonempty open subset, by the common-material sector in $x<0$ next to the seam. The two material half-spaces at a crossing overlap on the mirror plane and on both sides. In case of equality of far fields $U=U_A$ agrees with the actual $Z$ in $E$. Its restrictions to the chamber have zero trace on both faces by the physical boundary condition and the trace of $Z$. For the unrestricted test use $D'=Q$ below.

If $JO=O$, uniqueness for the fixed plane gives $Z\circ J=Z$. Moreover $J\Sigma=\Sigma$ since $\Sigma$ is the negative open exposed face. Let $H$ be the component of $G_A\cap G_{JA}$ containing $E$. The field $U\circ J$ is the physical solution in $G_{JA}$ and agrees with $U$ in $E$, hence in $H$. Now $JH=H$ by uniqueness of the component. Use
$$
                          D'=H\cap D.
$$
This is $J$-invariant and nonempty, since any interior point of $\Sigma$ has a fluid neighborhood common to $A,JA$ meeting $E$ and $D$. It is contained in $Q$ by the chamber partition. On every boundary point of $D'$ the continuous field from $G_A$ has value zero. Indeed a point on $\partial Q$ has this property already. A boundary point interior to $Q$ must lie on $\partial H$ and in $\partial(JA)$, since $H$ is relatively closed in the common open fluid. Approach through $H$ and use the equality there. This uses no identification of fields on any other component.

In either test take a nonempty connected component $D_1$ of $D'$. Both real components of $U$ belong to $H^1_0(D_1)$. For instance for either component $w$, truncate to $\operatorname{sgn}(w)(|w|-\epsilon)_+$. This has compact support in $D_1$ by continuity on the closure and zero value on the boundary. The truncations converge in $H^1$ by the chain rule, since the gradient is zero almost everywhere on the zero set. Interior mollification gives the assertion. The same argument works for any reflected component. The two functions are independent on $D_1$ by continuation in the whole connected fluid and the unit incident wave (a real combination of $\cos z,\sin z$ cannot decay at infinity unless zero). They are Dirichlet eigenfunctions at one by interior testing and density.

The first eigenfunction on $D_1$ can be taken strictly positive and is simple. Indeed compactness follows by zero extension into a ball. Absolute value preserves a minimizing Rayleigh quotient, and interior positivity for the nonnegative eigenfunction follows by the strong minimum principle since its Laplacian is nonpositive. Thus a real ground state cannot change sign, and simplicity follows by orthogonality. The first eigenvalue is strictly below one. In the even test, if $D_1$ is invariant it has an even ground state, and the two restrictions are even. Otherwise take the union with the disjoint component $JD_1$ and extend all three functions there by reflection. In either case, including the unrestricted test on $D_1$ alone, we obtain after extension by zero to $D$ a space of dimension three with all Rayleigh quotients at most one in the asserted symmetry class. In fact the third level in that class is strictly below one. If there were at most two levels strictly below one, a nonzero member of this space could be chosen orthogonal to them. It would then be an eigenfunction at one on all of $D$ by the spectral decomposition. In the even case the weak equation holds also against odd tests by symmetry. But it vanishes on the omitted open subset, impossible by continuation on $D$. This proves (HOU1).

## The full half of the constructed envelope

In O2–O4 take $b$ sufficiently small and then the necks sufficiently narrow. For the resulting $J$-symmetric envelope one has
$$
                         \lambda_3^+(D)>1.                         \tag{HOU2}
$$
To see it, in the limit of zero neck width the negative half consists, up to the segments of measure zero, of the central negative half of the small radial envelope and the three balls. The central part is Lipschitz including at the rim of its plane cut, is contained in a ball of radius $C b$, and has first level greater than two by shrinking $b$. The three ball ground states have the common level $\pi^2/s^2$ near one, with every excited level bounded away above one on a fixed small radius interval around $\pi$. One ball is fixed by $J$ and the other two are interchanged, so the even subspace of the three ground states has dimension two.

If there were three orthonormal even functions spanning a subspace of Rayleigh quotients bounded by $1+\delta$ for arbitrarily small neck widths, take a convergent subsequence of the radii and weak $H^1$, strong $L^2$ limits of the three zero extensions in one fixed large ball. They remain orthonormal and even and vanish almost everywhere outside the closed limiting pieces. Hence they belong to the Dirichlet space of those disjoint Lipschitz pieces by the trace theorem (the trace from the zero side is zero). Lower semicontinuity on each linear combination preserves the upper bound. This is impossible for fixed sufficiently small $\delta>0$ by the limiting even gap. This proves (HOU2) with a fixed strict margin. The choice can be made before tuning the radius in O4. The half is connected by its central part, negative tubes and balls.

The margin persists through sufficiently small $J$-equivariant $C^1$ changes of the envelope. Indeed the Rayleigh quotients change by multiplicative factors tending uniformly to one under pulled-back small diffeomorphisms respecting the plane cut and $J$. In the seam chart one may use the symmetric quadrant map of E on either side of the edge by extending $h$ smoothly to negative arguments. It respects $x=0$, since the diagonal is preserved. Relative maps, cut off transversely as in O2, carry the entire housing. Away from the seam one can use equivariant tubular motions, or extend face velocities and average over the two commuting reflections before taking their flow. The construction uses only changes with uniform small $C^1$ size. Changes of a buried wall alone have no effect on $D$.

Thus in particular the construction in C6 with all actual exterior logarithms removed still excludes **every** legal smooth completion of that fixed exterior. Its nonsymmetric buried face with an invertible pressure projection does not escape (HOU1). A $J$-symmetric exterior model seeking to avoid this obstruction must provide three strictly lower even levels on the entire half, regardless of the chamber's full multiplicity. Breaking $J$ on the exterior removes the even test. The unrestricted test remains.
