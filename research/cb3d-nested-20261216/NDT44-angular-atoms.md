# NDT44-06. A deterministic angular atom test on the full active multigraph

Let $Y_1,\ldots,Y_d$ be the full proper active correspondence over the disk annulus $0<t(X)<b$ of N293. Use $t(X)=-\log|X|$, and let $\eta$ be *any* circle point. Let $\sigma_\eta$ be the outer boundary measure of
\[
                 T_\eta(X)=\frac1d\sum_j P_\eta(Y_j(X))
\]
as in N293 §4. The following test requires neither simple branch continuation to an angular neighborhood nor a choice of conditional future.

Suppose $X_\ell\to\xi\in\mathbb T$, and for each $\ell$ some active $y_\ell$ over $X_\ell$ satisfies $y_\ell\to\eta$. Then
\[
               \limsup_\ell\frac{t(X_\ell)}{t(y_\ell)}
                          \ \le\ d\,\sigma_\eta(\{\xi\}).              \tag{1}
\]
In particular for every $\eta$ there is a countable exceptional list $E_\eta$ such that for *every* convergent approach pair to $\xi,\eta$, $\xi\notin E_\eta$,
\[
                              \frac{t(y_\ell)}{t(X_\ell)}\to\infty.   \tag{2}
\]
This is on all approaches having the specified limits, not just on nontangential visits.

## Proof

Pass to a subsequence realizing the positive upper limit $q$, finite by expansion. The symmetric functions
\[
             B_\ell(Z)=\prod_{j=1}^d
                    \frac{Y_j(Z)-y_\ell}{1-\overline{y_\ell}Y_j(Z)}
\]
are single-valued holomorphic on the annulus, bounded in modulus by one, and vanish at $X_\ell$. For all large $\ell$ they are not identically zero, as seen at a fixed interior point. For $G(Z,U)=-\log|(Z-U)/(1-\bar U Z)|$ the disk Green function, comparison gives
\[
                 -\log |B_\ell(Z)|\ge G(Z,X_\ell)-C_b t(X_\ell).
\]
Indeed the right side is nonpositive at the fixed inner edge by uniform smoothness away from the approaching boundary point. At the outer edge the Green term tends uniformly to zero for fixed $\ell$, and the unit bound suffices. The singularity at $X_\ell$ cancels or has a positive superharmonic surplus. This proves the comparison using subannuli if necessary.

Fix $Z$ and divide by $t(y_\ell)$. The left side is the sum of $G(Y_j(Z),y_\ell)/t(y_\ell)$, whose limit is $d T_\eta(Z)$ by the disk Green formula. On the right one obtains $q(P_\xi(Z)-C_b)$. Taking outer boundary measures yields $d\,\sigma_\eta\ge q(\delta_\xi-C_b\,d\ell)$, hence (1). Alternatively evaluate at $r\xi$ and multiply by $(1-r)/2$ as $r\uparrow1$. The contribution of the inner data tends to zero, and the outer Poisson integral gives exactly the atom by bounded convergence. The measure kernel is measurable by the same radial limit, and the atoms form a measurable countably enumerable relation (list the atoms of mass at least $1/j$ in angular order). By N293 §4, $\int w\,d\sigma_\eta=w(\eta)$ with $w$ continuous and strictly positive, so even the number of exceptions with upper limit at least $\delta>0$ is uniformly bounded by $d\,\sup w/(\delta\inf w)$.

## Actual consequences

At ordinary marked inputs with one genuine finite ordinary output, NDT44-01 gives a positive lower bound on $t(X)/t(y)$ along the ordinary terminal path for each other low output. Thus such incoming angular values belong to $E_\eta$ almost surely under the ordinary law. In particular a diffuse reverse part cannot be supported on that marked ordinary situation.

In contrast, on a tilted nonlattice transition of NCY43-20 between pole-bearing low vertices at least one individual forward low step has $\xi_i\notin E_{\xi_{i+1}}$, almost surely there. Otherwise the composition of the finitely many countably enumerable lists gives only countably many predecessors of the final angle, contrary to NCY43-20. There is thus at least one step satisfying (2) on every approach with those angular limits. Indeed for the *whole* low chain the ratio of final to initial depths must tend to infinity along every such chain of approaches, by the other steps' expansion. This sharpens a conclusion about atomic conditional laws to a deterministic obstruction to finding even isolated comparable-depth approaches. The argument does not force the rate of divergence of this ratio. It also does not convert the inverse-germ estimates with a finite mark to an infinite mark.