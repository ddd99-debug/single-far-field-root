# NBS46-4. More than half the ordinary input angles must carry joint motion

Use the hypotheses of NBS46-2. Define $J$ to be the essential support in the measure-class sense of all **joint** terminal angle marginals, either slot, from an exhaustion by positive compact restrictions on the actual normalization. Explicitly take the set where a sum of their nonnegative angular densities with strictly positive summable mass coefficients is positive. Let $A=\partial\mathbb D\setminus J$ and let $I$ be the analogous set inaccessible by both ordinary and joint motion. Thus $A$ is the disjoint union of $I$ and the ordinary inputs $M\setminus J$, up to null sets. In particular a joint marginal having positive density at an angle means actual terminal motion, not necessarily a positive-price atom. The sets are symmetric under conjugation; use symmetric choices of source restrictions. Write $P_B=P1_B$ for a measurable angular set $B$.

Then for every $p\in O_B$,
\[
                 2P_A(p)\le P_M(p),                                 \tag{1}
\]
with strict inequality when $M$ has positive length. More precisely, for the nonempty ordinary list guaranteed by N291,
\[
         P_{M\cap J}(p)>\tfrac12 P_M(p)+P_I(p),
     \qquad |M\cap J|>\tfrac12|M|+|I|.                              \tag{2}
\]
This includes arbitrary low ties and arbitrary total charge. In particular an ordinary mark is not merely present somewhere: a positive-length family of marked inputs has an actual joint neighbor on the same projected future.

Indeed repeat the subharmonic test of NBS46-2 with $u=P_A$, $U=\max(u(x),u(y))$, no subtraction. Its terminal value is zero on all joint departures. At an ordinary input $\xi$ it is $1$ on $M\cap A$ and $u(Y(\xi))$ on $M\setminus A$. Therefore the exact jump comparison and Green's identity give
\[
              2u(p)\le P_{M\cap A}(p)
                     +P(1_{M\setminus A}\,u(Y))(p)\le P_M(p).
\]
It is impossible that $A$ has full length by this same inequality. If $A$ is null, (2) follows from $M$ having positive length. Otherwise $u<1$ throughout the disk. The set $M\setminus A$ must have positive length by the inequality since $P_M(p)>0$. Hence the second inequality is strict. This proves (1)–(2).

For the pathwise interpretation, on a projected terminal path consider the property that **some** joint lift is present on some final segment of the path. It is a measurable countable chart and restart test invariant under shortening, hence deterministic conditional on the angle as in NLT43-1 §2. A projected test of failure has zero joint mass, by definition of the lifted path and by completing after earlier stops when needed. The comparison of the projected terminal laws then excludes that test for almost every angle in $J$. Conversely the compact-source null-set transfer shows that outside $J$ such a lift occurs on no terminal segment for almost every projected path. The same reasoning, or the unique ordinary list of NLT43-4, supplies the ordinary lift at a.e. angle in $M$. Thus almost every projected path conditional on the overlap in (2) admits **both** actual lifts simultaneously on a final segment. There is no independent Poisson restart through the ordinary mark. As in N285 §2 the bounded ordinary profile can be transferred along this joint edge by the mixed equation and finite-clock memory calculus. No through extension is asserted.

## A second incidence at some marked inputs

If $0<|M|<2\pi$, a positive-length subset of $M$ has **at least two distinct joint lifts**, in addition to its ordinary lift, on almost every projected terminal path conditional at those angles.

Suppose otherwise. Test $u=P_M$ and $U=\max(u(x),u(y))$ at the original pole. Its terminal value is one precisely on ordinary departures and on joint departures incident to $M$, and zero otherwise. At each compact restriction of the true source $-\Delta m$, ordinary mass is at most $2|M|$. Under the contrary hypothesis the joint departures with the $x$ endpoint in $M$ also have mass at most $|M|$. In fact this is a finite-list test with at most one lift per projected input, so there is no zero-price contribution by NGP40-01 and each price is at most one. The same holds for the $y$ incidence. Combining gives at most $4|M|$, even if one double counts some joint edges.

But the two genuine ovals in the Riesz identity of NBS46-2 give strictly **more** than $4|M|$ at the original pole. The non-strict bound is $8\pi u(0)=4|M|$. For strictness $u$ is a nonconstant harmonic function on the entire disk, so its outward derivative on either oval integrates to zero and is not identically zero. Identical vanishing would give constancy on the interior by Green's identity and then throughout the disk. Thus $s_0|\partial_n u|$ strictly improves $s_0\partial_n u$ on an arc since each oval is strictly inside the disk. The lower bound contradicts the compact-restriction limit. The argument makes no assumption of finite global charge. In the remaining case $M$ has full measure, so any joint terminal path already has two ordinary marked ends almost surely, and joint mass is positive by $Q\ge8\pi$ and the ordinary budget.

The two joint neighbors just forced need not themselves be marked. This statement alone does not supply an actual path between distinct marks in the proper-subset case.
