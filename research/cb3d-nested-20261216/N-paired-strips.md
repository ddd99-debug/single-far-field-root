# N365. Doubly marked joint germs persist up to every fixed power of angular depth

Use the actual charged one-sheet disk setting of NBS46-6, with $L\Subset K^\circ$. Arbitrary low ties and arbitrary total charge are allowed. Use its common path and pivot calculus, and the full pure comparison N264. Take a genuine joint terminal path carrying one ordinary mark at **each** endpoint on the same projected final segments. Write $a=\psi(x),c=\psi(y)$ and $A,B$ for the two opposite ordinary positions. Let $\xi,\eta$ be the respective circle endpoints. All assertions hold almost surely on this event under the actual compact-source laws. No singleton impression assumption.

1. For each fixed $p>1$, and every sufficiently small $r$, there is a simultaneous unramified graph over
\[
                 |x-\xi|<2r,\qquad 1-|x|>r^p .
\]
It is obtained from the actual terminal path. In particular it includes both ordinary marks. The states tend to their terminal values uniformly on these caps. The same conclusion holds over the other slot. No boundary extension is asserted.
2. Within angular distance $r$ of $\xi$, except for a set of length $O_m(r^m)$ for every fixed $m$, almost every projected terminal path has a mark and a genuine joint lift to a marked vertex. The lift can be required to end in the original simultaneous state neighborhood, with $|y_{\rm end}-\eta|\le r^{1/9}$. The analogous conclusion holds about $\eta$. The same graph on the entire *untruncated* open-side cap need not have been constructed.

The proof uses transverse dependence of the physical derivative and an angular Brownian test. In particular, neither direction of the underlying root graph has been assumed physically analytic through the terminal.

## 1. Preliminary scales and the nonzero column

Work on a terminal path where all the qualitative conclusions of NBS46-5,6 and N347 hold in both slots. The two disk depths are comparable along the path, by NBS46-6 applied both ways to the same positive compact restriction. Its potential divided by either Green coordinate tends to a positive finite value. Write $s$ for a late disk depth in either slot. We use along this path
\[
 \begin{gathered}
 |x-\xi|+|y-\eta|=O(s\log^4(1/s)),\\
 |a-a_*|+|c-c_*|\le s^{1-o(1)},\qquad
 {\rm dist}(a,L),{\rm dist}(c,L)\ge s^{1+o(1)},\\
                      T_{\rm rem}\le s^{2-o(1)},                    \tag{1}
 \end{gathered}
\]
where $T_{\rm rem}$ is remaining combined physical clock of $a,c$. For the first line, in ordinary disk Brownian motion at the first hit of depth $2^{-j}$ the probability before exit of moving distance $j^3 2^{-j}$ is $O(j^{-3})$ by comparison with the tangent supporting half-plane containing the disk. The estimate is harmonic measure of the semicircle in a half-disk from near its diameter, bounded by a constant times the height divided by radius, e.g. by odd reflection. Sum and use all dyadic first hits. The second line follows by NCY43-02 §1–2 for the univalent derivative uniformly in these enlarged cones with angular Lebesgue law, radial and transverse integration and Koebe. The last follows from the first-distance argument of NUC44-5 (2). These projected null assertions transfer by terminal comparison. Only the one-map univalent estimate of NCY43-02 is used.

On the prepared simultaneous analytic germ use the state $\mathcal Z$ of N363 §1 and the regular system
\[
               d\mathcal Z=V_a\,da+V_c\,dc .                         \tag{2}
\]
The state includes $F,G$ at remote anchors. We choose the representation so that
\[
                           C_*=(V_a)_G(\mathcal Z_*)\ne 0.           \tag{3}
\]
Indeed a physical through relation on this edge would give a through path between the two ordinary marks. N262, then N264 using $L\Subset K^\circ$, force identical physical first arguments, impossible on the retained joint component by continuation to a real wall. The analogous hypothesis for a longer through path between these same vertices is excluded in the same way. Thus use the two distinct marked through components of NBR43-3 with both internal paths of length zero. Its §§1–3 give independent $da,dc$ on the two-dimensional control space and invertible two-column matrices on the marked frames $(a,A),(c,B)$. Hence $dB/da$ at fixed $c$ is nonzero as a germ. In the target ordinary equation its coefficient in $dG$ is minus the nonzero ordinary pressure. The terminal pivot test gives (3). All uses of the control system concern identities evaluated on the actual path.

Use the local $V_c$ flow $\Phi$ as in N363 and the resulting holomorphic frozen value $G_0(c)=[\Phi_{c-c_*}\mathcal Z_*]_G$. Then on the true terminal path
\[
             G(c)-G_0(c)=C_*(a-a_*)+O(s^{2-o(1)}).                  \tag{4}
\]
Indeed the state increments on all late subintervals of combined clock length $t$ have norm $O_\epsilon(t^{1/2-\epsilon})$ and the error after subtracting the initial vector fields times the two increments is $O_\epsilon(t^{1-\epsilon})$. This is the bounded analytic coefficient stopped martingale estimate of NUC44-5 (3) applied to (2) in combined clock, with the same dyadic proof for Hilbert-valued terms. One may replace the initial fields by the final ones with this error by the first bound. Subtract the Taylor expansion of the flow component in $c$. This argument does not use an anticipative stochastic integral with the random endpoint. Here and below powers with $o(1)$ in an upper estimate allow any fixed small positive power loss.

## 2. Barriers in a positive fraction of dyadic annuli

For all large $N$ at least $\gamma N$ indices $N/8<j<N/4$ have a time of the original path with
\[
      1-|y|\asymp 2^{-j},\qquad |y-\eta|\le C 2^{-j}
\]
for fixed positive comparison constants. To verify it, condition ordinary projected Brownian motion on its disk exit $\eta$ and map to the upper half-plane with $\eta$ at infinity, using $i(\eta+y)/(\eta-y)$. In its plane clock the Doob transform by height is a Brownian horizontal coordinate and the norm of three independent Brownian coordinates vertically, as in N363. At times $4^j$, the four coordinates divided by $2^j$ follow the recursion $Z_{j+1}=Z_j/2+\sqrt{3/4}\,N_j$ with independent standard normal four-vectors. The visits to a fixed box with horizontal absolute value below one and vertical norm between one and two have a positive limiting frequency. For instance start with the stationary Gaussian made by the convergent series in past innovations, a factor of the two-sided independent shift, and apply the ergodic theorem. Any other finite start differs by a decaying vector, so use a slightly smaller box. Mapping back gives the stated property. It is a property of the projected terminal path up to shortening, hence transfers without conditioning the actual lift on another endpoint.

For each fixed small $h>0$ and each such large $j$, put $R=2^{-j}$. Throughout
\[
        R\le|y-\eta|\le 2R,\qquad 1-|y|\ge hR                      \tag{5}
\]
we claim
\[
                      |G(\psi(y))-G_0(\psi(y))|\ge R^{1+o(1)}.       \tag{6}
\]
The meaning is a lower bound by $R^{1+\epsilon}$ for each fixed $\epsilon>0$ eventually. Both analytical determinations refer to the same cap as on the actual path. The physical image of (5) tends uniformly to $c_*$ by (1)'s cone estimates.

Indeed start at the indicated time. Join that $y$ position to any point in (5) in a fixed enlarged Stolz cone at comparable depths, by a path of length $O_h(R)$ buffered by disks of radius $c_hR$. The anchor $G$ has a limit throughout fixed Stolz cones by NUC44-5 §1 because the path carries a mark. Its variation along these paths tends to zero by the Cauchy bound in a slightly larger region. The inverse equations with driver $(c,G)$ therefore continue throughout this path with the buffered disks, by the ordinary Picard and no-contact argument in N363 §1. This uses neither singleton impressions nor the conclusion of N363. The corresponding $x(y)$ lies in the unit disk. By Schwarz on a finite chain of these disks its depth stays comparable to $R$, and its change is $O_h(R)$. The physical $a$ and $c$ variations have lengths at most $R^{1-o(1)}$ by (1)'s enlarged cone bounds. Thus the straightened state equation or Taylor's formula in (2) extends (4) to this entire region, with remainder $O(R^{2-o(1)})$. Koebe gives $|a-a_*|\ge R^{1+o(1)}$ there. This proves (6) by (3). In particular the barrier concerns a function of the **single target projection**, even if other inverse germs are present at a test point.

## 3. Ordinary trials

Take $2^{-N-1}<r\le2^{-N}$. Start from an ordinary point on the original path at input depth $r$ (an arbitrarily close ordinary depth is sufficient). By (1) both disk starts are within $r^{1-o(1)}$ of their circle ends, and the state error is at most $r^{1-o(1)}$. Start a fresh ordinary Brownian trial in $x$, following the prepared inverse system, until circle departure, state-buffer exit, or either angular cap exit
\[
                 |x-\xi|<r^{9/10},\qquad |y-\eta|<r^{1/9}.           \tag{7}
\]
Any stopping constants depending on the original path are now deterministic. Before buffer exit the analytic inverse persists over interior $x$ by N363 §1. A target departure with input strictly interior is forbidden by that same no-contact test using the target mark. The two projected motions up to stop are ordinary Brownian in their own clocks, with completion allowed afterwards.

The following exceptional probabilities are $O_m(r^m)$ for every $m$. First, the two physical clocks used before the stops exceed respectively $r^{4/5},r^{1/12}$ with at most such probability. Indeed the physical images of both caps have areas $O(r^{9/10}),O(r^{1/9})$ by the Lebesgue differentiation argument of N363 §3, holding at the two given typical angles. The probability of staying in a domain of area $E$ for time $CE$ is at most $1/2$ for fixed large $C$, by the free planar heat kernel. Iterate over the clock. Consequently state deviations beyond $r^{1/40}$ also have at most such probability by (2) stopped at these clocks, with bounded analytic coefficients. Here one can use arbitrary even moments in the Hilbert martingale maximal inequality, or obtain the moments successively by Itô's formula for norm powers and Doob's inequality. In particular state-buffer exit itself is exceptional.

Furthermore, for the straightened state $\mathcal W=\Phi_{c_*-c}\mathcal Z$ the increment is a bounded coefficient times $da$ alone. This identity is along genuine continuations and the holomorphic change has no quadratic drift. Up to the stops, on removing such exceptional probabilities,
\[
                     |G(c)-G_0(c)|\le r^{1/3}                      \tag{8}
\]
throughout by the same arbitrary moment estimate with the smaller input clock. Norm constants are absorbed by the strict exponent gaps.

A target angular exit in (7) before the input stop costs $O_m(r^m)$ for every $m$. In fact that target path must cross every annulus in §2. At the chosen indices (5) is forbidden by (6) and (8), for all large $N$ depending on $h$. Starting at the first hit of radius $3R/2$, it must move at least $R/2$ while within depth $hR$ of the unit circle, before reaching the circle, even if its first move is back to the inner rim. Ordinary Brownian probability for this is at most $C h$, by comparison with the tangent half-plane at the nearest point of the circle. Equivalently the event of moving this distance before disk exit already has that upper bound from such a shallow start. Apply the strong Markov property in the target clock to the completed motion on disjoint annuli in increasing order, taking alternate chosen indices if needed. The bound is $(Ch)^{\gamma N/2-O(1)}$ plus the preceding exceptional probabilities. Since $h$ may be any fixed sufficiently small constant this proves the assertion. No independence of the two motions has been used.

## 4. Actual input caps, ordinary marks and integrated exceptions

On the input cap the driver $(a,F)$ is single-valued holomorphic with its fixed determination even off the lift. Until exit of that input cap or disk termination, the ordinary input trial thus has
\[
    {\Pr}\left\{\sup |(a,F)-(a_*,F_*)|>2r^{1/40}\right\}=O_m(r^m)
                \quad\text{for every fixed }m.                     \tag{9}
\]
Indeed absent the exceptions in §3 the lift is present and the state estimate holds up to that exit. Constants in the threshold can be increased for fixed choices of norms.

On $|x-\xi|<5r$, $1-|x|\ge r^{p+1}$ the same driver is uniformly within $O(r^{1/40})$ of its terminal value. Otherwise a scalar component has an excessive superlevel containing a point there and a connected crossing to distance at least a fixed fraction of that point's depth by the maximum principle. From the trial start the chance of meeting it while in the input cap is bounded below by a fixed power of $r$. To see this, join the start and the point by advancing first to depth $2r^{9/10}/10$, moving on a circular arc there, and then approaching the test point radially. This uses $O_p(\log(1/r))$ overlapping disks with radii fixed small fractions of local depth and buffered enlargements inside the input cap. Traversing them to smaller central disks costs at most a fixed factor per disk by Brownian scaling. A final loop around the point in an annulus at a fixed fraction of its depth has uniformly positive probability, and meets the crossing. This contradicts (9). The argument also works throughout the region between the starting point and the central radial segment by enlarging $5r$ to $r^{19/20}$, with an appropriately shorter connecting arc at the deep level.

Apply Cauchy on the buffered region just proved. Along the paths from the start moving on the arc at depth $r$ then radially to depth at least $r^p$, total driver variation is $O_p(r^{1/40}\log^4(1/r)+r^{1/40}\log(1/r))$ by (1). For deeper central points move radially inward a comparable distance. The regular inverse ODE, including the input ordinary equation, now supplies the asserted graph. Continuous variation of these paths gives one holomorphic element as in N363, and avoidance of the omitted continuum is again the true two-ordinary-position test. Both projections are locally regular on this graph since the reciprocal system is also regular in its state buffers and is driven by holomorphic data at every interior point. The chart obtained at any fixed depth here can be made consistent across adjacent dyadic scales. For this, choose the first path arrivals at the specified small depths, on the same original tail. Between arrivals of depths $r$ and $r/2$ the path stays at depth $\ge r/2$ and within $O(r\log^4(1/r))$ of $\xi$ by the dyadic estimate in (1). The same argument on this logarithmically enlarged cap gives the graph there. Hence analytic continuation on the original path identifies the elements on the overlap. A starting time on the path may be fixed first and then used for all late first arrivals.

For the length assertion run the input trial to circle exit. The probability density of disk exit within angular distance $r$ of $\xi$, **before** the artificial input cap exit, is bounded below by a fixed power of $r$. Indeed ordinary disk density there from the start is at least $c/(r\log^8(1/r))$ by (1). Contributions after prior cap exit have density at most $C r^{-9/10}$ by the disk kernel from that cap side and the strong Markov property. On nonexceptional paths the marks stay in compact ordinary buffers, and the joint output must reach the circle too. An interior limit there would give two distinct ordinary outputs at the input death, contrary to NRS-2–4. Terminal limits follow from bounded clocks or the bounded localized holomorphic martingales. Thus the asserted terminal property holds except on paths of superpolynomially small probability for this restricted exit test. Existence of an actual final lift with these terminal restrictions is a measurable tail property, deterministic conditional on the angle by §1 of N361. The density lower bound proves assertion 2.

This argument uses the true pair and its pure incoming coefficient in N264 and the nonextension comparisons. It does not supply an actual edge with both endpoints marked in each possible geometry. Arbitrarily long unmarked chains, the difference between every fixed power and unrestricted angular extension, and the other first-inward alternatives remain substantive issues.
