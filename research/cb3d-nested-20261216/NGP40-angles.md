# NGP40-04. Integration of finite diagram counts on analytic angle charts without hyperbolic returns

Here the vertices are points of finitely many intervals or circles with a finite nonatomic angular measure $\beta$ on their disjoint union. Use countably many open local charts of increasing real analytic diffeomorphisms $T$ between intervals, including their inverses. One can use measurable restrictions as the **charged** incidences. The following dynamical hypothesis concerns the **whole open charts**:
\[
 \text{No finite composition, defined on an open neighborhood of a fixed
 point, has derivative different from one there.}                    \tag{H}
\]
In particular this tests exceptional fixed points, not just a conull set of angles. Assume the two positive prices and the incidence change of measure of NGP40-03, and (1) of that note almost everywhere on whole charged components. Then
\[
                            Q\le 2|\beta| .                         \tag{1}
\]
More generally any bound $e+m\le c n$ on all finite subdiagrams integrates to $Q\le c|\beta|$. The result applies also on actual Brownian terminal germs over such angles when each chart sends the whole germ by local conformal substitution with its inverse. In that case it suffices that the underlying angular distribution be nonatomic and the germ measure satisfy the same change of measure.

The proof uses no implication from finite sparsity to a bound on a general infinite measured graph. It gives a specific additional sufficient condition. It does not assert (H) on the terminal set of a general obstacle.

## 1. Compact chart families admit almost invariant lengths

Cut the circles at finitely many points and ignore their countably many images under words. Restrict first to finitely many chart pairs on compact subintervals with open buffers. It suffices to prove the estimate for these restrictions, keeping all applicable marks. One can exhaust the whole edge set by increasing such restrictions. Use slightly larger compact intervals and their images within the buffers, with inverses included, so the original compact steps are interior to the enlarged steps.

Products of the derivatives of arbitrary admissible words of length $l$ in the enlarged compact system are bounded by $C_\delta e^{\delta l}$ for every $\delta>0$, and the same holds for reciprocals. Otherwise by inversion there would be arbitrarily long paths $t_0,\dots,t_n$ with log derivative sum at most $-2\delta n$ for a fixed $\delta>0$. For the partial sums $S_j$ of log derivatives, consider the indices $j$ at which $S_j+\delta j$ is a strict new minimum in scanning from the right, including $n$. There are linearly many such indices: the running minimum falls by at most a fixed constant per step and falls by at least $\delta n$ in all. At each such $j$ the derivative product on every prefix starting there is at most $e^{-\delta l}$.

These prefixes are defined on a common interval of radius $r>0$ about $t_j$, with derivatives bounded there by $2e^{-\delta l}$. In fact each enlarged step has a fixed smaller buffer in its open chart and the log derivatives are uniformly Lipschitz there. Induct along the path: at the $l$th position the displacement from the center is at most $2r e^{-\delta l}$. The sum of log distortions is bounded by a fixed multiple of $2r\sum_{l\ge0}e^{-\delta l}$, smaller than $\log 2$ for small $r$, and all steps lie within the buffers. Two of the many indices are on the same interval with centers within $r/4$ and order distance arbitrarily large, by a finite partition into short intervals. Their composition maps the closed radius-$r$ interval into its interior with Lipschitz constant below $1/2$. Its fixed point contradicts (H).

For a sequence $\delta_j\downarrow0$ put
\[
 f_j(t)=\inf_P\{\log P'(t)+\delta_j |P|\},
\]
where the empty path and all enlarged compact paths from $t$ are allowed. This is bounded for each $j$ by the preceding estimate, and Borel by countability of words. Appending a near optimizer after a step and using the inverse give
\[
    |\log T'(t)+f_j(Tt)-f_j(t)|\le\delta_j .
\]
Hence the positive lengths $d\lambda_j=e^{f_j}dt$ are preserved within factors $e^{\pm\delta_j}$ on open neighborhoods of the original compact steps. The bounds here need not hold with a uniform bound for $|f_j|$ as $j$ varies. A single weak limit of normalized lengths could lose almost all points of interest.

## 2. Keeping all scales of interval lengths

Take a countable basis of rational open intervals with compact closures in the base intervals and include the whole finite base. Pass to a subsequence on which every ratio of their $\lambda_j$ masses has a limit in $[0,\infty]$. Two mass sequences have the same scale if their ratio has a finite nonzero limit. These countably many classes are totally ordered by asymptotic size. For each class $\alpha$ choose a representative $a_j^\alpha$. Define
\[
 U_\alpha=\bigcup\{I\text{ in the basis}:\lambda_j(I)=O(a_j^\alpha)\}.
\]
The whole base is included at its top scale. These open sets increase with the scale. They are locally preserved by each open step where the almost invariant length estimate holds: map a small interval of bounded normalized mass and take a smaller basis interval in its image, then use the inverse. On $U_\alpha$ pass to a further common subsequence on which $\lambda_j/a_j^\alpha$ converges vaguely to a locally finite positive measure $\lambda^\alpha$, possibly zero. This compactness follows by finite covers of compact subsets by the defining intervals and diagonal selection on a countable dense system of compactly supported continuous tests. The open steps preserve these limiting measures wherever defined, by change of variables with factors tending uniformly to one. In particular their relative supports $K_\alpha$ in $U_\alpha$ are locally preserved. If $\gamma<\alpha$, then $U_\gamma$ misses $K_\alpha$ by the strictly smaller mass bound.

Consider first the vertices on $K_\alpha$. In every component of $U_\alpha$ take the cumulative $\lambda^\alpha$ length from a fixed interior base point. On $K_\alpha$ this coordinate is injective after omitting atoms and endpoints of complementary intervals, a countable deletion. Indeed a zero-length interval between two support points must have interior disjoint from the support. Ignore the countable saturation as well. On every connected step domain in these components the cumulative coordinate of the image differs from that of the argument by a constant, using preservation of interval measures. There are only countably many such domain pieces and interval components. Exhaust by finite selections of pieces and components. On each finite selection the number of distinct vertices in a ball of $n$ graph steps is bounded by a polynomial in $n$, uniform over the start: the coordinate is the original one plus an integer combination of a fixed finite list of offsets, each coefficient in $[-n,n]$, and there are only finitely many retained components. This works for arbitrary restrictions of the steps. Isolated vertices add no problem.

## 3. The residual set

Now take $t$ outside all $K_\alpha$. The upper set $\Lambda(t)=\{\alpha:t\in U_\alpha\}$ of scales is invariant under steps. It has no smallest member. Indeed for $\alpha\in\Lambda(t)$ take a rational interval about $t$ with closure inside $U_\alpha\setminus K_\alpha$. Its normalized mass tends to zero by the limiting measure, so its class is smaller. Enumerate the classes with the top one first and let $\alpha_n(t)$ be the smallest of the first $n$ in $\Lambda(t)$. Let $I_n(t)$ be the open interval component containing $t$ in $U_{\alpha_n(t)}$. These are nested and at every finite stage drawn from a countable list.

The intersection can have positive length. If so, any point $u$ in its interior lies in a strictly smaller scale than every member of $\Lambda(t)$. To see this take a rational interval with $u$ in it and closure within that interior. Its mass scale is at most $\alpha_n(t)$ for every $n$ by a finite cover of its closure, hence strictly below every member of $\Lambda(t)$ because there is no smallest member. Thus $t$ must be an endpoint of the nontrivial intersection. On this part one can label each point by a rational probe in the interior of its intersection and the side on which $t$ lies, using the first such probe from a fixed list. Among points with a given $\Lambda$ a probe and side determine at most one point: all the intervals $I_n$ are determined by the probe and $\Lambda$, and the endpoint is then determined. Hence the countably many labels are injective on each orbit. Restricting to the first finitely many labels gives components of bounded size. This part is invariant, since each step transports a sufficiently small interval on the indicated side of the point into the same sets $U_\alpha$ as the point, and the inverse has the same property.

It remains to treat $|I_n(t)|\to0$. For any one of the original compact edges $t\mapsto Tt$, whenever $I_n(t)$ is sufficiently small the step is defined with open buffer across its closure and
\[
                             T(I_n(t))=I_n(Tt).                     \tag{2}
\]
Indeed the selected scale is the same at the two points. The image lies in the target component, and each endpoint maps outside that open set at this scale, by local invariance at the endpoints. Choose the smallness threshold using the finite compact chart family, also keeping the closed intervals inside the base charts at the ends of steps. At stage $n$ retain edges for which both intervals have length below this threshold. These restrictions are increasing and exhaust the residual edges. Each step of (2) is now an analytic diffeomorphism on a neighborhood of a closed interval, carrying the closed interval onto another one.

## 4. Analytic maps returning to one interval commute

At fixed stage there are countably many intervals and step restrictions of the kind in (2). Include the scale with the interval name. Use any finite selection as an abstract graph of **whole interval maps**. Fix a reference interval in each connected component and transport along a finite spanning tree. The remaining maps give finitely many return maps on the reference closed interval, all increasing analytic diffeomorphisms across its endpoints. Their group consists of words in the open charts, defined on a neighborhood of the closed interval for each word. Any fixed point of a return word, including the endpoints, must have derivative one by (H).

This return group is abelian. Move the left endpoint to $0$. Every nonidentity member is tangent to the identity with a finite first nonzero higher order. If $f,g$ do not commute, their commutator $h$ is a nonidentity analytic germ of strictly higher tangency order than $f$ and $g$: for $f(x)=x+O(x^{p+1})$, $g(x)=x+O(x^{r+1})$ one has $f\circ g-g\circ f=O(x^{p+r+1})$ by Taylor expansion. Invert $f$ and $h$ if necessary so that
\[
        f(x)=x+a x^{p+1}+O(x^{p+2}),\quad
        h(x)=x+b x^{q+1}+O(x^{q+2}),\quad a,b>0,\quad q>p\ge1 .
\]
For $x$ in a fixed compact positive multiple range of $n^{-1/(q-p)}$ the first $n$ iterates of $h$ remain $x(1+O(nx^q))$ since $nx^q\to0$, by induction summing the increments up to $2x$. Thus
\[
  h^n(x)=x+n b x^{q+1}(1+o(1)),\qquad
  (h^n)'(x)=1+n(q+1)b x^q(1+o(1)),
\]
uniformly there, the second estimate by multiplying the derivatives. Taking multiples to either side of $(a/b)^{1/(q-p)}$ shows that $h^n(x)=f(x)$ at some interior $x_n$ with $n b x_n^{q-p}=a(1+o(1))$. There $(h^n)'(x_n)-f'(x_n)=(q-p)a x_n^p(1+o(1))>0$. This contradicts (H) for $f^{-1}h^n$.

Consequently the graph of points in the finite interval selection again has uniformly polynomial growth of distinct vertices. In tree coordinates a word is a product of a fixed finite list of commuting return maps with integer exponents bounded by the word length, followed by transport to one of finitely many target intervals. This bound applies after any measurable further restrictions on the maps. Exhausting the countable interval selection and then increasing the stage $n$ covers this last part.

## 5. Integration

On any one of the restrictions with uniformly polynomial ball count, NGP40-03 (5) gives
\[
     \int W_n(v)\,d\beta(v)=\int \#\{u:d(v,u)\le n\}\,d\beta(v).
\]
Thus $W_n$ is finite and subexponential almost everywhere, by Markov's inequality and summation for each positive rational exponential threshold. Apply NGP40-03 and let $\epsilon\downarrow0$. Its proof for $e+m\le c n$ is unchanged except for coefficient $c$ and no subtraction. Pass to increasing limits of the finite restrictions in each invariant part and sum the disjoint parts. For path germs as in the statement, every angle word returning to its starting angle is the identity germ except on a countable set: use analyticity on the countably many connected word domains. Omit this countable set and its saturation. Distinct path germs produced by a word from one starting germ therefore have distinct resulting angles, since identity germs give the identical path after conformal time change. The polynomial estimates are unchanged.

## 6. When the dynamical hypothesis follows from an actual terminal equation

On the compact chart hypotheses of R2362, suppose the physical boundary parametrizations themselves are real analytic through the charts, and a reference trace fails to continue through every possible vertex in physical coordinates. A hyperbolic return would then be impossible **even without an ordinary mark**. At a fixed point take the contracting direction of the loop. In analytic boundary parameters its steps have positive derivatives with product less than one. The scalar-coordinate unknowns now need not be solved for. In R2362 (4), the zero identity determines the source trace $F_i$ from the target $F_j$ with coefficient $\pm1$, known analytic terms and Volterra kernels in the two traces. In centers corresponding to the fixed loop, scale the radii by fixed positive factors so all child arguments have modulus at most $\lambda<1$ times the parent scaled modulus on small complex disks. This is possible by the strict product bound. With the true one-sided Taylor polynomials to order $N$ as centers, measure differences by the sup norm divided by the $N$th power of scaled distance to the center in each disk. The target evaluation costs at most $\lambda^N$, the integrals at most $Cr$ for disks of maximum radius $r$; the physical coordinates are known analytic functions with bounded derivatives. Choose $N$, then decrease $r$. The equation defines a contraction on analytic corrections with the specified Taylor jets: the polynomial residual vanishes through order $N$ by the actual smooth identities, and the corrections vanish through this order. The same uniqueness applies on real intervals with the same weighted norm, since the true smooth traces have the indicated Taylor bounds. Their equality to analytic functions on the intervals gives one-sided analytic continuation by reflection of the difference with zero boundary values. This contradicts nonextension. This proof uses the true two-entry equation and its common scalar kernels; it does not assume a new occurrence of the prescribed wave at another frequency.

Alternatively, when a genuine ordinary exit with the independent minor in R2362 is available at every vertex on the open chart system, a hyperbolic loop gives the repeating one-child tree in R2362, again contradicting the nonextension hypothesis. The required compactness in this argument involves only a single finite loop and its actual choices. Both applications require the corresponding hypotheses at the fixed point itself.

For arbitrary Green terminal germs these conditions are not proved. In particular if a physical coordinate is also unknown, two independent steps may be needed at one vertex. A single hyperbolic return then need not be a contracting **tree** for the full system. Nor may one assume that an almost everywhere set of isolated incidences contains open real analytic chart intervals. NGP40-02 illustrates why the extra dynamical information matters. These conditional comparisons are not a decision of the physical problem.
