# N112. Finite ring multipoles with independent complex phases cannot complete a pure double wall

Exploratory proof. No decision for unrestricted sources. This tests a possible exact NO construction from R970, including complex controls that are not covered by a common real quadrature. The main geometric device is the period argument of R1747 Appendix T. Here each ring has its **own** marking and both punctured coordinates can run up to their punctures. There is no omitted disk to keep Brownian clocks finite. The new points are normalization of the angular test uniformly in all these markings, and a stopped subharmonic function charging their changes.

## Statement

Let $p=e^{ikz}$ with $k>0$. Suppose the scattered field in an exterior end is represented by a finite sum of compact real-space coaxial circular multipoles, with arbitrary complex coefficients. Precisely, summands are finite linear combinations of meridian source derivatives at $(u_j,h_j)$, $u_j>0$, of
\[
 \left\langle \exp(ik\sqrt{Q_j})/\sqrt{Q_j}\right\rangle,\qquad
 Q_j=r^2+u_j^2-2ru_j\cos\varphi+(z-h_j)^2 ,
\]
where the brackets denote normalized averaging over $\varphi$. The constant $1/(4\pi)$ may be absorbed in the coefficients. Finitely many axial rotation-invariant point multipoles at $u_j=0$ are allowed as well. The field $p$ plus this physical outgoing sum has no regular real meridian zero arc off the source set at $r>0$.

Consequently an exact physical pure matching pair cannot be built from such a common scattered field. Even if the representation was given only on the end, the exterior minus the finitely many circles and points stays connected (one can also avoid the finitely many points of the open half-meridian). Analytic uniqueness gives the representation up to a source-free open patch of the actual wall. The result does not require that the putative meridian itself be analytic. It excludes one complete wall already. This is a restriction on a source construction, not a restriction on the allowed CB geometries.

## 1. Continuation and marks

Combine all terms at a given generator into one complex differential functional $L_j$. Drop any generator whose individual far coefficient vanishes identically. By Rellich and connectedness off that one circle its whole outgoing field vanishes there, and the zero germ stays zero on every continuation. If nothing remains the assertion is immediate. For arbitrary distinct remaining generators the individual far patterns are linearly independent. A zero linear combination radiates zero and thus vanishes off the union. Near any generator with nonzero coefficient its field then has a regular extension given by the others. The resulting global free outgoing solution must vanish, contrary to the choice of that generator. The identical argument applies after conjugating the coefficients and reversing the plane directions in a far transform.

Use $a=r+iz,\ b=r-iz$ with $a,b$ independent complex variables. Write
\[
 A_j=(a-u_j-ih_j)(b-u_j+ih_j),\quad
 B_j=(a+u_j-ih_j)(b+u_j+ih_j).
\]
Remove all lines of zeros of $A_jB_j$ and the line $a+b=0$. For each positive $u_j$, set $s_j=A_j/B_j$. The cosine part has the two periods
\[
 C_j=\frac1\pi\int_{A_j}^{B_j}
 \frac{\cos(k\sqrt v)}{\sqrt{v(v-A_j)(B_j-v)}}\,dv,\quad
 D_j=\frac{2}{\pi i}\int_0^{\sqrt{A_j}}
 \frac{\cos kt}{\sqrt{(A_j-t^2)(B_j-t^2)}}\,dt.                         \tag{1}
\]
At a real source-free point these are the two standard real segments, and $C_j$ is the physical cosine average. On the cover use transported arcs or bounded local choices as specified below. In the double cover of the $v$ sphere with branch points $0,A_j,B_j,\infty$, the doubled arcs give an integral basis of first homology by their unit intersection. The differential is holomorphic off the one point at infinity. The puncture does not change the first homology. Continuation of the physical cycle gives $m_j C_j+n_j D_j$ in each such basis, where the integers are primitive. Scaling by $B_j$ reduces the marking motion, up to an overall sign, to the single coordinate $s_j$ in the sphere minus $0,1,\infty$. One turn around a puncture fixes the local short vanishing cycle up to sign and adds an integral multiple of it to a companion up to the same sign. This follows by transporting the short arc within a disk containing just the colliding branch points and using intersection preservation. Powers of the turn have norm at most $C(1+|l|)$ for $l$ turns. These arguments are the period construction of R1747 Appendix T §1, applied separately to each generator. Differentiation of the source coordinates keeps the same marking by local transport, since the integer matrices are locally constant. For axial point terms the square-root sign is all that is needed.

The two entries continued from the physical germ are indexed by $\epsilon=\pm1$. Each contains the plane $\exp(\epsilon k(a-b)/2)$, the cosine periods just described with **the same marks** for the two entries, and the single-valued sine quotients with coefficient $\epsilon i$. The functionals on the entries are $L_j$ and $\bar L_j$, respectively. This is the continuation of the physical field and its complex conjugate. A real zero arc gives a common complex curve germ by local analytic set theory in two variables (isolated zeros cannot carry the arc). On the universal cover of the complement of the deleted lines take the connected normalization of a closed irreducible curve component containing such a germ. Choose a germ carrying a real subarc so $a,b$ are both nonconstant, and choose a regular starting point. The entries are not identically zero by the plane at the real end.

Pass to a simply connected uniformizing surface of this normalization, a disk or the plane, and run Brownian motion until exit or for infinite time, respectively. All that is used below is the conformal Brownian image property for holomorphic maps, together with elementary stopped square and harmonic estimates. Time for a complex coordinate means quadratic variation of its real part, so in that time the image is ordinary planar Brownian motion. A constant map has zero clock. One can localize first in relatively compact charts throughout. If both coordinates stay bounded for the whole lifetime, both clocks are finite almost surely, because planar Brownian motion leaves any bounded disk. They would converge to finite limits. Every deleted linear factor also has finite clock and avoids zero even at this limit, almost surely by polarity of points (a constant factor is already nonzero). Thus the path would converge in a single evenly covered neighborhood of the complement. The curve is closed there, and the local proper finite normalization plus connectedness of the path tails give a unique limit on the normalization. Lifting once more gives an interior limit on the uniformizing surface, impossible almost surely. This is the local end argument of R1747 Appendix T §4. It follows that every large height $\max(|a|,|b|)=e^T$ is reached almost surely.

## 2. Charging all changes of marking

On the $s_j$ spheres choose disjoint small disks about the three punctures, with smaller concentric disks for changing charts. Write $\mathcal K$ for the compact complement of the **smaller** open disks. Let $Q$ be the sum, over the rings, of the spherical Brownian clocks spent on $\mathcal K$, where the clock element is
\[
                         \frac{d\langle\Re s_j\rangle}{(1+|s_j|^2)^2}.
\]
The disks can be chosen so that $\mathcal K$ contains the annuli used for counting excursions, as specified below. Stop at the first large height or $Q=\delta T$, whichever occurs first. Denote the stop by $\tau_T$. The small constant $\delta>0$ will be fixed independently of $T$. With no rings, $Q=0$.

The subharmonic function used to pay for this stop is
\[
        G=\sum_{u_j>0}\log\sqrt{|A_j|^2+|B_j|^2}.
\]
Indeed $\log|B_j|$ is locally harmonic, and the Laplacian in the $s_j$ plane of $\tfrac12\log(1+|s_j|^2)$ is $2/(1+|s_j|^2)^2$. Thus the full drift dominates $Q$. The bound $G\le C_0+C_1\log(2+\max(|a|,|b|))$ holds everywhere, and
\[
                        {\mathbb E}G(\tau_T)\ge G(0)+{\mathbb E}Q(\tau_T).       \tag{2}
\]
To justify the inequality, stop the local martingale obtained by subtracting the full drift and use Fatou on its difference from a deterministic upper bound. Negative excursions at simultaneous near-collisions of $A_j,B_j$ have the safe sign. At a stop by $Q$ at least one $s_j$ lies in $\mathcal K$ by closedness and continuity of the clocks. This implies
\[
                       \min(|a|,|b|)\le C_2,                                   \tag{3}
\]
because all the ratios approach 1 uniformly when both coordinates are large.

For any prescribed $\varepsilon>0$, take $\delta$ sufficiently small. With probability tending to one as $T\to\infty$, throughout the stopped path, in bounded sector charts,
\[
          \max_j\log(2+|m_j|+|n_j|)\le\varepsilon T.                  \tag{4}
\]
Here is the clock estimate in detail. For each $s_j$ use an inner radius $r_0$ at each puncture and exit radius $2r_0$ in local conformal coordinates, with disjoint slightly larger disks. Take the deleted radius for $\mathcal K$ below $r_0/2$. Outside the visits starting at $r_0$ and ending at $2r_0$, subdivide by small successive displacements in a fixed finite collection of charts. One convenient rule is to start a puncture visit whenever the current position is within $r_0$ and otherwise to run to a fixed small spherical displacement, even if this last piece briefly enters a puncture neighborhood. Use a displacement small enough that the piece stays on $\mathcal K$ and in a single chart. Then the visits start at radii between $r_0/2$ and $r_0$, apart from a possible initial visit. Each new visit after an exit requires an ordinary displacement. Every ordinary piece completed costs one bounded matrix change. Its spherical clock duration, conditionally on its beginning, has a fixed positive chance to exceed a fixed positive constant. This follows in the finitely many charts by the planar Brownian displacement estimate and local comparability of clocks. Thus the number of completed ordinary pieces before $\delta T$ units of charged clock is at most $C\delta T+O(1)$ with probability tending to one. For example apply the exponential lower-tail bound obtained by multiplying the conditional bounds for the Laplace transforms of the durations. This count may be made on the unrestricted spherical Brownian path, extending a time-changed path after its clock end if necessary. It bounds the stopped prefix without any independence of the different $s_j$.

During each puncture visit use the logarithm of the local puncture coordinate. This is planar Brownian motion up to a vertical exit line, at a starting distance bounded by $\log 4$ except for a fixed initial point. The maximum displacement $L$ has tail at most $C/t$ for $t\ge2$, uniformly. The horizontal part follows from harmonic hitting probabilities for an interval. For the vertical part use the Cauchy exit distribution from a half-plane and the strong Markov property at the first vertical displacement of the chosen size. The exit value has conditional probability at least $1/2$ of going at least as far in that sign. Powers of the single puncture turn therefore cost at most $C+\log(2+L)$ in logarithmic norm for every prefix of the visit. This cost has a uniformly bounded conditional exponential moment of some positive order. The exponential upper-tail bound for its sum over the first $\lceil C\delta T\rceil+O(1)$ visits gives an upper bound $C'\delta T+O(1)$ with probability tending to one, enlarging $C'$ as needed. A last incomplete visit is bounded by completing it on the same extended Brownian path. The finite initial mark and bounded sector choices do not affect the conclusion. This proves (4).

The following elementary estimates will also be used uniformly up to the stop, outside events of probability tending to zero. Each of the finitely many nonzero linear factors of $A_j B_j$, and $a+b$, has modulus between $\exp(-T^3)$ and $C e^T$. This is planar Brownian motion stopped within the latter disk, using the logarithmic probability of hitting $\exp(-T^3)$ first, which is $O(T^{-2})$. Include also $a-a_*, b-b_*$ for fixed centers different from the initial points. For
\[
          X=\log(a-a_*),\quad Y=\log(b-b_*),
\]
and for logs of any of those factors, the clocks are at most $T^{10}$ with probability tending to one. Indeed after additionally stopping at the small-radius threshold the real parts are bounded by $C T^3$, and the square martingale identity bounds expected clocks by $O(T^6)$. The sum, difference or constant multiples of these logs also have polynomial clock bounds.

For any one of these holomorphic images there is with high probability **no** subpath in a horizontal strip of fixed width with real displacement at least $cT$ for any fixed $c>0$. This holds simultaneously for every translate of the strip. In Brownian time, a subpath of duration at most $T$ with this displacement costs an exponentially small Gaussian tail on a covering by intervals of length $2T+2$ starting at integers. A longer strip subpath contains an interval of length at least $T-2$ starting at an integer on which the imaginary part stays within a fixed distance of its starting value, also exponentially unlikely by independent increments. Polynomially many intervals suffice.

## 3. Growth and angular confinement with independently varying marks

Write $M=\max(|a|,|b|)$, $l=\min(|a|,|b|)$. For any fixed $c_0>0$ work where $M\ge e^{c_0 T}$, on the good events above. The two nonplane terms are bounded by
\[
                  \exp(C T^3+C\sqrt{M(1+l)}).                         \tag{5}
\]
Indeed $|A_j|+|B_j|\le C M(1+l)$. In (1) choose bounded-sector cycles joining the branch points without extra turns. One can take contours in a disk of radius $C(1+|A_j|+|B_j|)$, with lengths bounded by that quantity times a constant, staying away from the finite branch points by at least a fixed multiple of $\min(1,|A_j|,|B_j|,|B_j-A_j|)$. For example scale by the larger modulus. For two close points take a short enclosing loop and a loop around one of them and the third point through the gap, using fixed sectors of the close-pair difference. Otherwise use compactly many bounded charts. The two loops lift to the doubled-arc basis up to bounded changes. These choices are bounded-sector markings at the respective punctures of $s_j$. They give at worst polynomial losses in the moduli and inverse separations and the stated bound for the cosine. The same bound applies to finitely many source derivatives, by fixing these contours on sufficiently small source neighborhoods of radius $\exp(-C T^3)$ and using Cauchy estimates. The sine terms follow from their entire series or cosine averages over a line segment. Point multipoles need only the root estimates. Since $B_j-A_j=2u_j(a+b)$ for rings and (4) holds, (5) follows. In particular
\[
         k|\Re(a-b)|/2\le C T^3+C\sqrt{M(1+l)} .                       \tag{6}
\]

When the moduli are comparable choose $S^2=ab$. The sharper bound for each nonplane term is
\[
                     C (1+T^3)e^{\varepsilon T} e^{k|\Im S|}/M .       \tag{7}
\]
Here $A_j,B_j=S^2+O(M)$, and the short cosine and sine terms have spatial square roots $S+O(1)$. For the companion scale the integration variable $v=A_j x$ in the doubled-arc description. The absolute integral without the cosine has the bound
\[
 C|A_j|^{-1/2}\int\frac{|dx|}{\sqrt{|x|\,|1-x|\,|1+\Delta_j-x|}},
 \qquad \Delta_j=B_j/A_j-1 ,
\]
along $[0,1-2|\Delta_j|]$ and a bounded-sector detour to 1. It is $O((1+|\log|\Delta_j||)/M)$ by rescaling the last portion. On this path $|\Im\sqrt v|\le|\Im S|+C$. The factor $\Delta_j$ varies by at most a small relative amount on a fixed small complex source neighborhood, since $B_j-A_j=2u_j(a+b)$ and $u_j>0$. The same estimate therefore holds for the source derivatives by Cauchy, using local contours for each source value. This verifies (7) with the lower bound on $|a+b|$. These are the estimates of R1747 Appendix T §3 with the separate markings retained.

A further fact is needed in fixed ratio bands away from $|a/b|=1$. There, even when $\varepsilon T$ is **not** small compared to $\log M$, a traversal of an order-one band in $\Re(X-Y)$ with $M\ge e^{c_0T}$ has probability tending to zero. We give details because a bound uniform over independently changing source marks is necessary.

Write
\[
     \xi=a/S,\qquad u_*=(\xi+\xi^{-1})/2,\qquad c_*=(\xi-\xi^{-1})/(2i).
\]
Then $(r,z)=S(u_*,c_*)$. Here $\xi$ ranges in compact charts separated from $0,\infty$ and the unit circle. If $|\Im S|\le M^{2/3}$, (7) and the opposite plane magnitudes force $|\Re(a-b)|=O(M^{2/3})$. Thus $|\Re(\xi-\xi^{-1})|=O(M^{-1/3})$ since $|\Re S|\asymp M$. The function tested is not identically zero.

Otherwise take $\Im S>M^{2/3}$ by sign choice. We recall the precise high-exponential coefficients of Appendix T §3 (9)–(10). For entry $\epsilon$, let $L_{j,+}=L_j$, $L_{j,-}=\bar L_j$ and define
\[
 \begin{split}
 F_{j,\epsilon}(\xi)&=L_{j,\epsilon}\{e^{ikhc_*}J_0(ku u_*)\},\\
 G_{j,\epsilon}(\xi)&=\gamma_0 L_{j,\epsilon}\left\{
 e^{ik(hc_*+u u_*)}
   \int_0^{\infty e^{i\vartheta}}\frac{e^{ikv}}{\sqrt{v(v+2u u_*)}}\,dv\right\},
 \end{split}
\]
where $\gamma_0\ne0$ is fixed on the chart and $G$ is used only for rings. For points the first formula has the analogous axial far coefficient. After multiplication of the nonplane term by $S e^{ikS}$ the result is
\[
          \sum_j \frac{m_j-\epsilon}{2} F_{j,\epsilon}
                      +\sum_{u_j>0} n_j G_{j,\epsilon}
                  +O\left((1+\sum_j(|m_j|+|n_j|))M^{-1/3}\right).       \tag{8}
\]
For points take $m_j=\pm1,n_j=0$. For the short arc expand the root $S-hc_*-u u_*\cos\varphi+O(M^{-1})$. For the companion in (1) leave $\sqrt A$ by $t=\sqrt A-v$ along the upper ray displayed above to length $M^{1/3}$, and return straight to zero. In compact subcharts take $\sin\vartheta>c>0$, $\Re(e^{i\vartheta}\bar S)>c|S|$, with the ray uniformly separated from $-u_*$. Such choices cover the closed upper half of the possible arguments of $S$ and the fixed annulus by finitely many subcharts. The straight part is strictly smaller in modulus than both endpoints and has imaginary part below $\Im S-c'M^{1/3}$, so is negligible after normalization. On the ray use
\[
 (A-t^2)(B-t^2)=v(2\sqrt A-v)(\sqrt B-\sqrt A+v)(\sqrt B+\sqrt A-v)
\]
and $\sqrt B-\sqrt A=2u u_*+O(1/M)$. The exponential decay along the ray permits extension to infinity with the indicated error. The resulting companion is in bounded sectors, with continuous choice of orientation on a chart. The argument is uniform on small fixed complex source neighborhoods and thus survives all fixed derivatives.

For each entry the $F$ and $G$ appearing in (8) are linearly independent on every such chart. For the $F$ this follows from the independent radiation patterns and axial symmetry in §1. A linear relation involving the $G$ can be continued around a simple zero of $u_*$ in the $\xi$ plane. The logarithmic coefficient of each $G_{j,\epsilon}$ is a nonzero constant times $F_{j,\epsilon}$. In detail, the ray integral as a function of $q=2u u_*$ satisfies
\[
                  q I''+(1+ikq)I'+(ik/2)I=0.
\]
To see this, rotate with $q$ into the positive imaginary ray, set $v=qx$ and integrate the derivative of $\sqrt{x(1+x)}e^{ikqx}$. The analytic solution with value one at zero is $e^{-ikq/2}J_0(kq/2)$. Reduction of order gives a second solution with its nonzero logarithmic multiple, and the ray integral actually grows logarithmically as $q$ tends to zero on that ray, by integrating from 1 to $1/(k|q|)$. Continuation off zero and differentiation in the positive-radius source variables keep the asserted logarithmic coefficient after the factor $e^{ik u u_*}$ is restored. Thus the jump of the proposed relation kills every $G$ coefficient. Independence of the $F$ finishes the argument.

Choose the entry whose plane modulus is at most 1. If the displayed vector of coefficients of $F,G$ in (8) is nonzero, its norm is bounded below by $1/2$, and $1+\sum(|m_j|+|n_j|)$ is bounded by a fixed multiple of that norm. Divide by the norm. At a common zero a **unit** linear combination of the listed analytic functions is $O(M^{-1/3})$. If the entire vector vanishes then every $n_j=0$ and $m_j=\epsilon$ for every generator. The two nonplane sums are then pure opposite exponentials with the short root choices (up to common signs). Their product is $O(M^{-2})$, contradicting the unit product of the planes. This is where it matters that there is no arbitrary additional entire Herglotz term.

Consequently on a fixed small chart with fixed marks the allowed values of $Z=X-Y$ lie in a union of a bounded number of sublevel sets of area $O(e^{-b_0T})$ on any chart of bounded size, with $b_0>0$ independent of the marks. Indeed $a/b=e^Z+O(e^{-c_0 T})$ there and we may replace the argument by $e^Z$ using uniform derivative bounds. For the sublevel estimate on unit combinations, compactness of the unit coefficient sphere and of smaller charts gives finitely many neighborhoods where some finite-order real directional derivative of a real or imaginary part is bounded below in modulus. Otherwise a unit combination would vanish as a germ. On each such neighborhood use slices in that direction and the divided-difference estimate for a function with $j$th derivative bounded below, giving sublevel length $O(\epsilon_0^{1/j})$ for threshold $\epsilon_0$. A derivative of order zero gives an empty small sublevel. The real analytic alternative for small $|\Im S|$ works the same way.

We make precise why no union over all marks is needed. Divide the paths of $X,Y$ into pieces by stopping each time either moves a fixed small distance from its start on the piece. With probability tending to one there are only polynomially many pieces, by the polynomial clock bound and the Brownian small-time displacement estimate, for example using intervals of length $T^{-4}$ on a mesh in each clock. Use a slightly enlarged band of ratios and the lower height $e^{c_0T/2}$ on pieces meeting the stated high band. The distance is chosen small enough for the arguments of $S$ and $\xi$ to stay on bounded charts, allowing both signs of $S$ and a fixed finite number of alternatives on overlaps. The local period bases needed in (8) extend on these small charts. Indeed the choices lie in bounded sectors of $B_j/A_j-1$, whose nonzero value changes by at most a small relative amount there, since $u_*$ stays away from zero. In particular all possible marks for this piece and those charts are fixed from its initial data. One may use the same estimates with $c_0/2$ from the start of that piece. This selection is adapted, and the small-area assertion is used as a necessary condition only on the portions satisfying the estimates.

In its own clock, the nonconstant $Z$ from each such stopping point is planar Brownian motion up to stopping, extendible as such. Conditional on the initial data its expected occupation of the corresponding fixed sublevel sets up to a polynomial clock is at most $T^{-L}+C T^L T^{C'}e^{-b_0T}$, by discarding the first $T^{-L}$ units and using the plane heat kernel bound afterwards. Take $L$ larger than the mesh and piece count powers by a fixed ample margin. Markov's inequality shows that the total clock spent in the permitted sublevel sets while traversing the high band is with probability tending to one less than $T^{-2}$. An order-one displacement on any clock interval that short is itself excluded with high probability by the Brownian mesh estimate. A constant $Z$ has no traversal. This proves the asserted prohibition of high traversals of a fixed ratio band, in either direction, with probability tending to one.

## 4. The contradiction

Fix a large constant $C_3$ so that when $\Re(X-Y)\ge C_3$ and $M\ge e^{c_0T}$, (6) forces
\[
                  |\Re(a-a_*)|<|a-a_*|/2 ,
\]
and use the exchanged conclusion on the opposite band. The choice uses only the coefficient of $\sqrt{M(1+l)}$ in (6) and is independent of $c_0>0$. In these respective regions $X$ or $Y$ thus stays in a horizontal strip of fixed width on every connected segment.

Take $\varepsilon<1/8$ and the corresponding fixed $\delta$ in (4). First the probability of reaching $M=e^T$ at the stop tends to zero. Otherwise examine the last segment from $M=e^{T/2}$ to that level. Except for the preceding rare events, it cannot traverse either band $[C_3,C_3+1]$ or $[-C_3-1,-C_3]$ of $\Re(X-Y)$. It must therefore be either entirely in one of the two unbalanced regions above or entirely in the comparable region $|\Re(X-Y)|\le C_3+1$. In the former case the strip prohibition for $X$ or $Y$ gives a contradiction. In the latter case $\exp(X+Y)$ can never be positive real on that segment. If it were, $ab$ would differ from a positive number of order $M^2$ by $O(M)$, hence $|\Im S|=O(1)$. By (7) both nonplane terms have modulus less than 1, contradicting the two zero equations. So $X+Y$ stays in a horizontal strip of width $2\pi$ despite real displacement $T+O(1)$, again excluded.

Next, for every fixed $c\in(0,1)$ the probability of a stop by $Q$ with $M\ge e^{cT}$ also tends to zero. By (3) the endpoint must be deep in an unbalanced region. On the last segment from $e^{cT/2}$ to the stop, the high ratio band prohibition now with the smaller exponent prevents leaving that same unbalanced region. The corresponding strip prohibition applies to the dominant coordinate. In this argument (7) need not be small when $S$ is real. This is precisely the reason for the uniform normalization over the actual independent marks in (8).

It follows that $\log(2+M(\tau_T))/T$ converges in probability to zero and is uniformly bounded, whereas $\Pr\{Q(\tau_T)=\delta T\}\to1$ if there are rings. This contradicts (2) and the upper bound for $G$. With points only there is no clock stop, so the first probability assertion alone is a contradiction. This proves the stated obstruction.

## Boundaries of this argument

It is not justified to replace the actual compact spatial source by finitely many circular multipoles. Even a smooth wall source has a continuum of meridian labels. For it the deleted lines need not be polar for a coordinate motion. The independent-radiation and unit-combination estimates above are also not uniform under an unbounded number of labels or orders. NCO-1 uses an entire quadrature under a common-phase assumption and reaches a different support class. R998 with a smooth incident belt cannot be reduced to this argument, since the two plane terms and the paired exponential coefficients in (8) would change. No assertion on the full axial strict nesting question follows without a further argument.