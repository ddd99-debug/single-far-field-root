# Critical density and the cost of interpolation in the actual pressure problem

## YC1. A quantitative test for the method of Y

We use PD1–PD4 from [pressure-disk.md](../cr-20261221/pressure-disk.md) and the actual chart of U10 and Y, within a small neighborhood of one fixed finite member. All estimates below are uniform only with stated bounds. In particular the constants need not be uniform as the passages in U degenerate. Let
$$
                F(s,\theta)=\frac{p_Q-p_E}{2s}                    \tag{YC.1}
$$
with the scaled normalization of Y and the reading parameter $s$ of Y2. The constant real matrix and nonzero analytic scalar in converting from the physical pressures preserve all the equalities. We use the full real pair in (YC.1). The bodies, the isolated complete doublet and its basis, both true pure-plane exterior quadratures and the three-control retuning are those of U. The conclusions below control interpolation of these genuine outputs.

Use successively distinct positive radii $R_j$, all sufficiently small. At the $j$th radius put
$$
   b_j(D)=\prod_{i<j}
        \frac{|R_j-R_i|}{R_j+R_i-2D R_iR_j},\qquad
         \mathcal D_D=\{s:\Re s>D|s|^2\}.                          \tag{YC.2}
$$
We give two estimates. For the first, the graph need not solve the seam equations. Work with bounded graphs and pressure frames in the indicated neighborhood, with uniformly bounded relevant shifted charts, and in particular the positive graph bounds of (PD.1) with power three. Require the small positive-coordinate changes to be holomorphic in such regions, differing from identity by $O(|s|^3)$. This holds with margin in Y including Y19. In defining norms of a velocity one includes the corresponding **analytic** velocity bounds in slightly smaller such regions as well as real geometry and frame norms. Precise finite choices are specified in YC2. Thus we are assessing the analytic construction, not a putative inverse on unrestricted smooth shapes.

**Derivative cost.** Suppose a genuine variation preserves all previous readings to first order and changes $F(R_j,\cdot)$ to first order by $h_j$. Then for some fixed $M,C,D>0$,
$$
                    \|\dot{\mathfrak g}\|_*
                   \ge C^{-1}\frac{R_j^M}{b_j(D)}
                                       \|h_j\|_\infty .             \tag{YC.3}
$$
Here $\mathfrak g$ includes the signed graph and basis, the dependent retuning can be included or estimated. The same estimate holds for a difference of endpoints replacing the derivative, with the difference of their outputs, whenever all previous readings agree between endpoints. The radius bound can be chosen with $D R_i<1/4$ for all radii being used. It suffices to retain any subset of previous small radii in (YC.2).

Consequently **there is no simultaneous interpolation with a fixed polynomial cost in $1/R_j$ at divergent density**, even for one requested constant unit change on the new circle while preserving the old ones. More quantitatively, take any finite or infinite ordering of successive distinct readings and use a bound $C_n$ for such unit changes within each bin $2^{-n-1}<R_j\le2^{-n}$. If $N_n$ is the number of distinct radii inserted there, then
$$
         N_n\le 1+C'\big(1+n+\log^+ C_n\big),\qquad
           \sum R_j=\infty\ \Longrightarrow\
                         \sum_n 2^{-n}\log^+ C_n=\infty .           \tag{YC.4}
$$
The implication refers to the small-radius tail. This is an obstruction to extending the uniform inverse estimates, including any argument using only polynomial losses in the new radial scale.

**Actual recorrection cost.** For every fixed nonnegative integer $a$, if the two endpoints solve all the seam orders and the corresponding scheme has the stronger finite bounds in YC3, one has instead
$$
 \|F^{\rm new}(R_j,\cdot)-F^{\rm old}(R_j,\cdot)\|_\infty
           \le C_a R_j^a b_j(D_a)\,\|\Delta\mathfrak g\|_{*,a}.     \tag{YC.5}
$$
The previous readings must agree as above. Here $D_a$ can be taken fixed with a common disk for the input bounds and all the required finite orders. In particular along a sequence of endpoints solving the first $j$ readings, with cumulative costs summable in those norms,
$$
                  \sum_j
      \frac{\|F^{j-1}(R_j,\cdot)\|_\infty}{R_j^a b_j(D_a)}
                                       <\infty .                  \tag{YC.6}
$$
The extra norms for high orders concern a finite number of Taylor remainders in the positive complex wedge in addition to real smooth bounds. The proof will show that an individual all-order endpoint also satisfies the upper bound in (YC.5) with $F^{\rm old}$ omitted and the last norm replaced by one, if its prior readings vanish. Thus (YC.3) alone is **not** a proof that cumulative correction is impossible. For example at $R_j\asymp1/j$ the single-output upper bounds permit arbitrarily high inverse powers in the quotient after division by $b_j$. In particular the cost obstruction for a unit change cannot simply be applied as an obstruction for a true residual of unknown size.

## YC2. Uniform analytic difference bounds

We describe norms and uniformity. In real charts take the graph and the matrix parameters of the finite smooth construction through a sufficiently large fixed $C^k$ order, and use the corresponding difference norm. Physical variations are in the fixed signed wall chart, with the real spectral controls given by their analytic map. On a small fixed coordinate neighborhood the Dirichlet exterior and bordered chamber inverses and the remote parameter derivative are bounded. Hence the pulled-back fields in the real quadrant boxes of PD2 have bounded $H^1$ norm with differences bounded by that real norm of the parameter difference. This follows by using the specified PD2 quadrant map for the actual pullback near the seam, as allowed in U and E. If changing pullback charts, the real change is smooth, with bounded derivative in finite norms. For the same conclusion one may keep the exact material pullback in these boxes from the outset by extending the given boundary motions in the collars. This uses the same frame moments and the same fixed incident wave. The derivatives of the interior frame are included. On a prescribed positive domain
$$
        \mathcal D_{D_0},\qquad |\Im\theta|<c_0\Re z,
$$
use the bound of $|H|/|z|^3$ for the positive graph in PD, and its difference with the same weight. On another such domain bound the corresponding change $\mathcal U(s,\theta)-s$ from reading coordinate to true positive coordinate with weight $|s|^{-3}$ and its differences, using the common scaled units. It is sufficient for this second bound to work at real angles. Fixed scale changes are absorbed into constants. These finite bounds, and their indicated difference or velocity versions, are the conventions of $\|\,\cdot\,\|_*$. For velocities in a chart it suffices to bound the input terms of the graph parameterization instead when they imply these same estimates on slightly smaller domains by the chain rule. In Y9, Y19 the coordinate reversion has a flat perturbation, so this holds there.

In the notation of PD2–PD4 take $\delta=\kappa\sqrt t$ with fixed small $\kappa$. The deformed variational forms on each common box have norms, inverse norms and required fixed derivative bounds polynomial in $1/t$. Differences of the forms satisfy the same estimate times $\|\Delta\mathfrak g\|_*$. Indeed the deformed arguments stay in the indicated positive domain with room for disks of radius $c t$, so ordinary Cauchy estimates apply also to the differences. The remaining arguments are real. The zero-boundary inverse identity in PD3 and the use of the old real $H^1$ fields as lifts in PD4 now give the corresponding $H^1$ difference estimate with a polynomial in $1/t$. The smooth estimates on a smaller box at the reading used in PD4 apply also to this difference: the added terms are derivatives of the coefficient differences multiplying one of the solutions, whose required local derivative bounds are polynomial. The same conormal conversion in PD4 therefore yields a polynomial bound times the input difference norm. For a velocity one can directly differentiate this system, including the lift, instead of assuming a common strip for a long parameter interval. All estimates are uniform at small $t$ since the coefficient closeness needed in PD3 concerns the base geometry alone.

PD4 covers $\Re z>D_1|z|^2$ for sufficiently small $|z|$. There $1/t$ is bounded by a fixed power of $1/|z|$. Compose with the coordinate change, taking a smaller disk $\mathcal D_D$ so that disks of radius $c|s|^2$ about both images stay inside the continuation region, and both images stay within $C|s|^3$ of $s$. The difference from composing one function with different arguments is controlled by Cauchy's estimate on these disks, with the same kind of polynomial bound. The conormal normalization in (YC.1) adds at most fixed powers. Thus for some fixed $M$,
$$
       \sup_{s\in\mathcal D_D,\ \theta\ {\rm real}}
           |s|^M |\Delta F(s,\theta)|
                              \le C\|\Delta\mathfrak g\|_* ,        \tag{YC.7}
$$
and likewise for the derivative. Holomorphy is understood componentwise, by continuing the **two real pressures**. The geometry-derivative version follows also by uniqueness of all the complex evaluations from real meridian parameters. There is no continuation of the buried wall assumed here.

## YC3. Using the all-order endpoint information

For (YC.5) add the following finite high-order bounds on the two graphs and their differences. Choose a large $N$ after the requested output power $a$ and the finite regularity losses described below. On the positive complex domain require the ordinary Taylor expansion in $z$ through degree $N+4$, with remainder bounded by $C|z|^{N+5}$ at real angles, and the analogous differentiated estimates through the fixed orders used below (one may instead impose the bounds with derivative losses of two powers by taking more terms first). Include the differences of the expansions and remainders with these weights in $\|\Delta\mathfrak g\|_{*,a}$. Use sufficiently high finite real graph orders as in E, with their difference norms, to obtain the fields in the real charts through $N+4$ derivatives. All fixed smooth bounds and this finite list of weighted bounds are understood to be uniform. In particular any constants in the estimates of the real inverse and the coefficient extractions are retained. No such assumptions on general competing materials are being asserted.

These are natural norms for the Y construction. In the positive reference scalar the controls of Y19 satisfy the required fixed flat estimates, with summable changes available by respectively increasing the finite weights in Y18. The V terms have ordinary asymptotic expansions on the smaller complex regions through any preassigned order. One way to see the latter assertion with bounds for their sums is to use the fixed V sector wider than $\pi/2$ for those terms alone. Each fixed angular derivative has a polynomial bound by the strip in V3, and all fixed real derivatives of their convergent sum are bounded on the real arm. Subtract a Taylor polynomial of sufficiently large degree at the real angles. On each dyadic annulus use the two-constants estimate on the two sides of the positive ray, in logarithmic radial coordinates as in Wd2 of [wide-application.md](../cr-20261221/wide-application.md). It gives any prescribed power on a slightly smaller sector still wider than $\pi/2$, choosing the initial degree high enough, then discarding unneeded terms. This gives uniform estimates on the finite sums with uniform input bounds. Alternatively the same argument applied to increments with a high real-norm bound and complex sum bound, both taken summably small, gives summable changes by first dividing by their sum. The real graph, exponential chart corrections, reversion and evaluation on a slightly smaller complex disk preserve these finite weighted norms by the elementary product and chain estimates, using extra orders for differentiation. For use with more than one fixed power one may require the relevant controls successively at increasing finite orders. The cost assertions below are conditional on the stated bounds, not on a global uniformity between the different starting members of U.

We give the analytic remainder argument at the field level. Denote by $W$ any of the real physical fields in the quadrant chart of PD2. At such an endpoint its real corner expansion is ordinary through every order by E and the actual seam equations. For the two endpoints being compared the differences of the real Taylor coefficients and remainders in these charts have the corresponding bounds times $\|\Delta\mathfrak g\|_{*,a}$, up to any stipulated finite order after increasing the input orders. Indeed use the finite extraction and weighted remainder estimates of E for differences of graphs and pulled-back fields. At these endpoints every logarithmic term vanishes, so the resulting differentiated remainders have ordinary power bounds by using a few extra terms. This uses only the endpoint compatibility, even if a graph straight-line interpolation between them would have logarithmic terms.

In the notation of PD2 let $P_N(X,Y,\theta)$ be the polynomial through total degree $N$ in $X,Y$ of that particular real field. For the pullback with argument $Z_\lambda=X+\lambda f(X,Y)$ set
$$
           W^{\rm app}_\lambda
             = W + P_N(Z_\lambda,Y,\theta)-P_N(X,Y,\theta).
$$
This lift has exactly the required boundary values. Indeed $P_N$ vanishes on both axes, and the two polynomial terms cancel outside the support of $f$. Its residual under the deformed strong differential operator is supported where $X\asymp t,\ 0\le Y\le C\sqrt t$. There it and its derivatives through the fixed finite orders of PD4 are bounded by
$$
                            C_N t^{N/2-C_1},                       \tag{YC.8}
$$
where $C_1$ is independent of $N$. The same bound for the difference of the residuals holds with an additional factor $\|\Delta\mathfrak g\|_{*,a}$. To verify this, the term $W-P_N(X,Y,\theta)$ on that support already has the high real Taylor remainder bound, with each fixed spatial derivative costing at most a fixed power of $1/t$. The coefficients of the deformed operator and their differences cost fixed powers as in YC2. The residual on $P_N(Z_\lambda,Y,\theta)$ equals $1+\lambda f_X$ times the undeformed divergence-form operator on $P_N$, evaluated at $Z_\lambda,Y,\theta$. This identity follows algebraically from the change of variables, or by continuation from real $\lambda$. The undeformed operator has a Taylor expansion to the required orders at those arguments from its explicit graph formulas, the positive complex Taylor bounds and ordinary real Taylor bounds for the other arm. Its application to $P_N$ vanishes in degrees $\le N-2$ by the real field equation. All the remaining terms are bounded by $C_N(|Z_\lambda|+Y)^{N-1}$ before additional derivatives. Differentiation in the fixed scaled boxes and multiplication by the Jacobian cost only a fixed further power. The same reasoning for differences uses the product rule for finite differences and the stated difference bounds. This proves (YC.8).

The true field minus this approximation has zero boundary values. Apply PD3 and the local estimates in PD4 again. Its derivative at the observed point is $O_N(t^{N/2-C_2})$, including the difference estimate with its norm factor, for a fixed $C_2$. In the difference equation include the difference of the operators acting on the first such error, whose energy and required local derivatives already satisfy the bound with only fixed polynomial losses. The lift contribution from $W-P_N(X,Y,\theta)$ is equally small. At $Y=0$ the remaining polynomial derivatives from the two sides in the common direction are identical for each endpoint. Indeed the real all-order pressure equalities and the common nonzero metric factor of PD4 imply equality of the signed $\partial_Y$ Taylor coefficients in powers of $X$. Hence the two evaluations of these polynomials at $Z_\lambda$ cancel, before taking the endpoint difference.

It follows that the difference of the unscaled pressure errors, and also each error itself, has bound $C_N t^{N/2-C_2}$ in the deformed region with the appropriate difference norm for the former. Here $t\asymp\Re z\le |z|$, so increasing $N$ gives every desired positive power of $|z|$. Conversion to $F$ in the common reading parameter uses the same disks and the Cauchy estimate of YC2, with room for the fixed power losses. Thus on a fixed smaller disk
$$
            \sup |s|^{-a}|\Delta F(s,\theta)|
                            \le C_a\|\Delta\mathfrak g\|_{*,a}.     \tag{YC.9}
$$
The single-output version has a uniform constant on the right. Disk sizes in this argument use only the low-order margins of PD and the domain of the imposed Taylor bounds. They need not be decreased with $N$ when the latter bounds hold on a fixed region.

## YC4. Separation factors and a check on the critical case

Use $w=1/s-D$ on the disk in (YC.7) or (YC.9) with its corresponding constant $D$. This maps to the right half-plane. At a previous positive $R_i$ the evaluation $w_i=1/R_i-D$ is positive. The bounded functions in those estimates vanish at every $w_i$ under the previous-reading hypotheses. Divide by the finite product of $(w-w_i)/(w+w_i)$; these factors have modulus one on the boundary and the quotient has the same supremum bound by the maximum principle, for example after conformal mapping to the unit disk and taking larger and larger circles there. At $R_j$ the modulus of the product is exactly (YC.2). This proves (YC.3) and (YC.5) at each fixed real angle, and hence their uniform forms. Repeated factors are allowed for any proved higher zero multiplicities. Summing the bound on newly canceled residuals gives (YC.6).

Within a bin as in (YC.4), the same factor is at most $4/9$ because the radii are within a factor two and $D R_i,D R_j<1/4$. At the last insertion of a finite group of $N$ readings in the bin, (YC.3) gives
$$
              C_n\ \ge\ c\,2^{-(n+1)M}(9/4)^{N-1}.
$$
The statement holds for any finite initial segment even for an infinite list. This proves both claims of (YC.4). The calculation explicitly allows arbitrary fixed polynomial costs in the analytic control norms, including an arbitrary fixed power from the normalization of the output. There is no assumption of a uniform lower bound for an arbitrary compact operator.

For an illustration of the loss at the harmonic scale $R_j=r_0/j$, the product equals
$$
          b_j(D)=
          \frac{(j-1)!}{\prod_{i=1}^{j-1}(j+i-2D r_0)}
                       \asymp_D \frac{(j-1)!\,j!}{(2j-1)!}
                       \asymp_D \sqrt j\,4^{-j}.
$$
Take $r_0$ small and fixed. The comparison follows by summing the $O(1/(j+i))$ changes in the log denominators, and then from the central binomial estimate. An inverse uniformly controlling a prescribed unit change therefore has at least exponential cost at these radii. In contrast, if the old physical residual already vanishes at the previous readings and has the uniform all-order bounds, the same separation factor is an upper-bound multiplier on that residual by (YC.9). Thus an exponential lower bound for **unit** interpolation does not rule out a critical-density solution. A missing step would be a right inverse or a nonlinear construction with costs matched to the normalized physical residuals, including the intermediate changes. The sparse inverse in Y does not furnish this bound.
