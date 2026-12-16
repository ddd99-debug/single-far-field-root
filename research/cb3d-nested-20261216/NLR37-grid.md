# NLR37-1. Unscaled transfer at arbitrarily selected records outside a small diagonal tube

## Setting and statement

Use N243 on the physical one-axial-puncture alternative. In particular the same two marked joint coordinates $X,Y$ move up to $T$, the time either record of either combined sign reaches $2n$. No extension after $T$ is needed. Use either one fixed ordinary start on a real oval or the finite positive law of N241. Take either sign $j$. Its *short* profile and records are those of N243, so near the puncture
\[
   a_j(x)=\log^+ J_j(x),\qquad
   J_j(x)=\max_{1\le |b|\le2,\ \text{both radial determinations}}
                      |Z_j(x,b)|,\qquad Z_j(x,b)=\sqrt{x-b}\,U_j(x,b).
\]
An individual short hit of any threshold $u\in[n,2n]$ means the first hit of that **one short sign** by either projection. No other sign, no distant gate, and no tied second threshold is included in this definition. Only hits by $T$ are used. Denote the hitting coordinate by $x$, its partner by $y$. Use the following bad event $B_u$ at this hit:
\[
 |y|\le1,\quad |x-y|\ge n^{-\beta},\quad
                    a_j(y)<u-n^{-\alpha}.
\]
An additional stop before the hit is allowed. There exist fixed small positive $\alpha,\beta$ for which, on the mesh
\[
 {\cal Q}=\{n+p n^{-\alpha}:p\in\mathbb Z_{\ge0},\ n+p n^{-\alpha}\le2n\},
\]
one has for some $c>0$
\[
                     \sum_{u\in{\cal Q}}\Pr(B_u)=O(n^{-c}).           \tag{1}
\]
All \(n\) sufficiently large are allowed. In particular the expected **total missing width** of such hits, even under biased selection of a winning level, tends to zero in the precise sense at the end below.

### Single-sign domains

Let $K^j_u$ be the filled short superlevel including the origin, and $g,\Phi,\ell,d$ the Green function, exterior parameter, outer radius and capacity for this compactum. The maximum principle argument of NLG37-low applies to the one sign. Conjugation interchanges the sign superlevels, so the two radii are equal and also equal to the outer radius of the filled two-sign superlevel at $(u,u)$. Filling does not change the outer radius. Thus uniformly $d\asymp\ell\to0$ and $D_0=1+\log(1/\ell)=o(\log n)$ by N183. No selection of levels will be needed. On $|\Phi(z)|\le2$ in the exterior the crude barrier suffices:
\[
       e^{-u}J_j(\Phi(z))\le
                  \exp[-c_0 n(1-|z|)/D_0].                         \tag{2}
\]
Indeed $g\le C D_0$ on the physical disk of radius 2 by the logarithmic potential formula. Compare $\log J_j-u$ with $-c_0 n g/D_0$ on the exterior part of that disk. Use the actual compact-end bound on the outer circle, the zero boundary values of $g$ and $g=-\log|z|\ge1-|z|$. On the fixed complement of the small physical disk the same bound follows directly on decreasing $c_0$. At a short first hit $x$ lies on this boundary and $y$ is exterior or on the boundary, since both paths started in the exterior and neither could enter a filled component without a short hit. A simultaneous boundary contact is good for (1). On the exterior $|y|\le1$, if $a_j(y)$ is cut off, $J_j(y)$ is bounded on that fixed compact region.

### Two angular length estimates

Choose a fixed small $\epsilon>0$ and put
\[
 t_0=n^{-1-\epsilon},\qquad t_1=n^{-1+\epsilon}.
\]
At an ordinary contact angle draw either of the two bent paths of NLG37-low with angle $\theta\pm\kappa(1-r)$. On the other leg ending at $w=R e^{i\phi}$, $y=\Phi(w)$, use $\phi\mp\kappa(R-s)$. All estimates are uniform under the two choices of bending, with $0<\kappa<1/10$ fixed. Depth is always $t=1-r$ or $1-s$, even on the second leg. Call the part $0\le t\le t_0$ the last part and use length zero if it is absent. Let $L_0$ be the sum of the two physical lengths there. Call a point on either path active if
\[
                      J_j\ge e^{u-n^{\epsilon/2}}.
\]
Let $L_1$ be the sum of the physical lengths restricted to active points at depth $t\le t_1$. We claim
\[
 \mathbf E[L_0^2; |y|\le1]\le C t_0,\qquad
 \mathbf E[L_1^2; |y|\le1]\le C t_1\,\operatorname{area} E_u,         \tag{3}
\]
with a fixed physical constant $C$ and
\[
 E_u=\{|\xi|\le2:\ u-2n^{\epsilon/2}\le \log J_j(\xi)\le u\}.
\]
Quantities supported on a hit are zero otherwise. The first bound is the angular area estimate on both legs. For the contact leg, the contacting angle has bounded density by completion in N241, now with $K^j_u$. For the other, from the stopped interior $w$ complete independently to $\xi=e^{i\psi}$ with its Poisson law. The conditional probability of $|\psi-\phi|\le 1-R$ is at least an absolute constant when $R>1/2$. For either leg a point at depth $t\le t_1$ is consequently within angular distance $2t$ of the completed angle on an event of conditional probability at least an absolute constant. The completed angle has bounded density. This is valid on events specified by the stopped pair. For clarity one may extend each stopped disk coordinate by ordinary disk Brownian motion to its boundary, preserving its marginal law from a point of modulus $O(\ell)$.

For $L_0$, Cauchy–Schwarz gives the factor $C t_0$ multiplying the integral of $|\Phi'|^2\,dt$. On the cone just described, distortion at fixed hyperbolic distance compares this derivative to its value on the radius of the completed angle. The rest follows from the area formula. For the active bound the indicator cannot simply be moved to the center of the cone. At a path point $z$ at depth $t\le t_1$ attaining the active threshold, a disk of radius $t/8$ about $z$ has at least half its area at points satisfying the bounds defining $E_u$ after projection. Indeed $u-\log J_j\circ\Phi$ is nonnegative superharmonic and has center value at most $n^{\epsilon/2}$. The entire disk projects to the small physical disk by the exterior map estimate. Distortion of $\Phi'$ is bounded on this disk. Hence the integrand $|\Phi'(z)|^2$ times the active indicator is bounded by
\[
    C\,t^{-2}\int_{\substack{||z'|-(1-t)|\le t/8\\
                    |\arg z'-\psi|\le4t}}
             |\Phi'(z')|^2\mathbf1_{E_u}(\Phi(z'))\,dA(z')
\]
whenever the completion is in the indicated angular window. Integrate over the completed angle of bounded density and then over $t$. For each $z'$ the $t$ range is comparable to $1-|z'|$, and the angular range has length $O(t)$, so the integrated factor is bounded. Cauchy–Schwarz over a depth of at most $t_1$ now proves the second claim. This argument does not insert any angular independence of the two physical endpoints.

### Kernel estimate for an individual hit

Write $D=|x-y|\ge n^{-\beta}$. Work outside $L_0>c_1 n^{-\beta}$ with $c_1$ small enough. We claim
\[
 \frac{|Z_j(x,b)+Z_j(a,y)|}{e^u}
       \le C n^{C_2\epsilon} D^{-1} L_1+O(n^{-10}),\qquad
 \frac{|Z_j(x,b)|}{e^u}\ge 1-C L_1-O(n^{-10}),                       \tag{4}
\]
for the initial opposite tests $a,b$ of modulus 2 and determinations transported on the disjoint rectangle of NLG37-low. Here $C_2$ is independent of the three small parameters. For the anchor bound use the mixed rectangle on the $x$-leg from depth $t_1$ to the tip and on the opposite short test annulus, allowing an extra turn to reach the required radial mark. At $t_1$ both short values are exponentially suppressed by (2). The mixed coefficient is bounded since the $x$-leg is in the small disk. The active length has the indicated cost. The inactive part deeper than $t_0$ has length $O(\log n)$ by the crude distortion bound $|d\Phi|\le C |dt|/t$ there and the shallower part has length at most $L_0$. Their normalized cost is negligible.

For the first estimate use the **exact** Riemann formula (5) in NLG37-low, with its continuation and kernel bounds (6)–(8), on the two genuine legs. We detail how to adapt the starts of the regular terminal portions in order to handle a potentially large inactive physical length. Trace either leg backwards from its endpoint until its displacement from that endpoint first reaches $c_2D$ for small fixed $c_2$, using the whole leg if it never does. In this initial region the cross-ratio is in $|\tau|\le1/2$, so
\[
              |\mathcal R|\le C,\qquad |d\mathcal R|\le C |d\xi|/D
\]
with the analogous inequality on the other leg. The first possible exit is at depth at least $t_0$ since $L_0\le c_1 n^{-\beta}$ and $c_1\ll c_2$. For the $y$-leg beginning at depth $1-R>0$ the exit is also beyond a backwards interval of length $c_3 R(1-R)$, by the distortion and quarter theorem estimate of NLG37-low. Thus after each exit the separation and metric bound (7) of that note holds, including distance from the running point to its own endpoint. The regular kernel values at the exit allow (8) there with elapsed metric starting at this exit. Up to depth $t_1$ the metric after the exit is $O(\log(t_1/t_0))=O(\epsilon\log n)$. Hence
\[
                  |d\mathcal R|\le C n^{C\epsilon}|dt|/t
\]
in this range after exit. If exit has occurred, the length of this leg between depth $\max(t_0,\text{terminal depth})$ and exit was at least $(c_2-c_1)D$. At some point in that range $t|\Phi'|\ge cD/(1+\epsilon\log n)$. Bounded logarithmic distortion along the bent path, $|d\log|\Phi'||\le C|dt|/t$, gives $t|\Phi'|\ge c D n^{-C\epsilon}$ everywhere in the later range up to $t_1$, meaning here and above larger depths. This proves $|d\mathcal R|\le C n^{C_2\epsilon}|d\xi|/D$ there too. Lengths of inactive portions are treated as in the anchor estimate. Beyond $t_1$ all along each leg the level suppression in (2) beats every power of $n$, and the metric up to the fixed physical base point costs $O(\log n+D_0)$ at most. The kernel bounds are polynomial there, also on a still regular segment by the integrable metric over these depths and $D^{-1}\le n^\beta$. The fixed corner value is bounded, and the kernel at that corner is polynomial. The joint weighted field vanishes at $(x,y)$. Substitution proves (4). No diagonal term of the axisymmetric equation was dropped.

### Summation and implication for biased selection

At a bad hit with $L_0\le c_1 n^{-\beta}$, the $y$ anchor has relative modulus at most $\exp(-n^{-\alpha})$ by its own short test, or is exponentially negligible on a fixed compact region. Therefore (4) forces
\[
                    L_1\ge c\, n^{-\beta-\alpha-C_2\epsilon}.
\]
The area sets $E_u$ in (3) overlap at most $C n^{\alpha+\epsilon/2}$ times at each physical point. From (3) and Chebyshev, the sum in (1) is at most
\[
 C n^{\alpha+2\beta-\epsilon}
       + C n^{-1+3\epsilon/2+3\alpha+2\beta+2C_2\epsilon}.
\]
Choose $\epsilon$ small enough for the second exponent to be negative when $\alpha,\beta\le\epsilon/10$, and then take $\alpha=\beta=\epsilon/10$. This proves (1).

For any one common stopping time up to $T$ (even selected retrospectively), let $Q$ be the larger clipped combined $j$ record and $M$ the smaller. For all mesh levels in $(M+n^{-\alpha},Q]$, the larger-record projection is the only one to have attained that level. Classify its first attainment of that level by its combined gate. If this is a short hit, it is a first short hit in the precise sense of the statement. If also $|y|\le1$ and $D\ge n^{-\beta}$ the hit is in $B_u$. Hence the portion of $Q-M$ chargeable to these separated short-low hits has expectation $O(n^{-c-\alpha})$, apart from a total endpoint rounding of at most $3n^{-\alpha}$. Equivalently an upper bound for $Q-M$ is the rounding, plus $n^{-\alpha}\sum_{u\in{\cal Q}}\mathbf1_{B_u}$, plus the mesh widths in this interval at which the first combined hit is distant, short with a partner above 1, or short-low with $D<n^{-\beta}$. The first two error terms are uniform in every such stopping choice and thus also in the opposing threshold of N243 (7).

The last three classes have **not** been disposed of by this estimate. In particular the small-diagonal probability from a logarithmic martingale is not an integrable upper bound for its unscaled missing width. This argument uses the actual one-puncture premise and the full radial equation, but no property distinguishing the plane from a smooth mixed correction at the far gate. It neither rules out mixed pairs by itself nor proves the sought physical N theorem.