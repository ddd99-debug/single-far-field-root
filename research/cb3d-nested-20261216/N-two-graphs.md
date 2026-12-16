# N197. From the pair maximum to two analytic height graphs

Use (6) of N195 with the fixed price of N196. The upper bound there concerns only available pairs. We show how to use it without presuming that every joint height is available. Work on the true two-turn radial cover. Write $s=s_i$, $M=M_i$, $r_i=M/s$, $t=t_i$. At $u=0$ name the two selected heights $a_1,a_2$ in increasing modulus. Pass to a subsequence. There are two cases:
* In the bounded case $r_i\to r<\infty$, the two initial values divided by $s$ tend to $A_1,A_2$, with $|A_1|=1,\ |A_2|=r$. Put $c=A_1-A_2$. By N191, $c$ is real.
* In the unbounded case $r_i\to\infty$, $a_1/s\to A_1$, $a_2/M\to A_2$ of modulus one, and the initial derivative $F_x\to\gamma$ with $1/2\le\gamma\le C_*$. Here $A_2$ is real, since N196 bounds the two $H$ by $\exp(O(s))$ up to $2M$, and integration from the smaller anchor gives $|\Im a_2|=O(s)$ by the equations at the larger one.

The bounded case is impossible. In the unbounded case, after passing to a subsequence and a change of scale and center of $u$, we obtain on all fixed disks two analytic height graphs $A,B$ with actual marks and
\[
       A/(s e^u)\to\eta,\qquad B/M\to\xi,\qquad
       |\eta|=|\xi|=1,\quad M/s\to\infty,\quad M\le s^{1+1/20}.       \tag{1}
\]
The scales on the right are the new ones. Moreover $b(u)\to0$ locally uniformly and the initial $\lambda_*(b(0))=O(s)$. All limiting assertions on disks below permit a single diagonal choice on disks of slowly increasing radius.

## 1. Local propagation of near-maximal witnesses

For $x=\Re u\ge0$ define
\[
 f(x)=\min(\sqrt r\,e^x,e^{2x})\quad\text{in the bounded case},
       \qquad f(x)=e^{x/\gamma}\quad\text{otherwise}.
\]
At each fixed $u_0$ in this half-plane there are points $u_i\to u_0$ with witnessed pairs satisfying the following limits, in the indicated order:
\[
 \begin{array}{ll}
 (a_1-a_2)/s\to c,\quad a_1a_2/s^2\to A_1 A_2 e^{2u_0}
                                                    & (r<\infty),\\
 a_1/s\to A_1e^{u_0/\gamma},\quad a_2/M\to A_2        & (r_i\to\infty).
 \end{array}                                                        \tag{2}
\]
At these witnesses $\limsup\lambda_*/(s f(x_0))\le1/40$, $x_0=\Re u_0$, along a choice made by nondecreasing real parts in the limit. These need not initially be individual analytic graphs over the whole disk.

Here is the propagation argument. Start with (2) at zero. At any such witness the smaller modulus $m$ satisfies, with room,
\[
               \tfrac15 f(x_0)<m/s<6 f(x_0)
\]
for sufficiently large indices. In the bounded case this follows from the product and the difference. If $m/s\le f/4$, the product divided by $s^2$ is at most $(f/4)(f/4+r+1)+o(1)<r e^{2x_0}$, using $f\le e^{2x_0},\sqrt r e^{x_0}$. For the upper bound use the square root of the product and, for $r\ge2$, the fact that the larger modulus is at least $(r-1)s/2+o(s)$. 

Run Brownian motion in the $u$-disk of radius $1/100$ about $u_i$. Stop if the smaller modulus leaves $[s f(x_0)/10,10 s f(x_0)]$ or the price reaches $s f(x_0)/20$. In the bounded case stop also at larger modulus $100(1+r+f(x_0))s$. In the unbounded case stop if the larger height moves by $M/4$. Up to these stops the pair is available. In the bounded case N191 applies from the witness and keeps the displacement of the difference $o_{\Pr}(s)$ throughout. In the other case the true anchor at the smaller height and N196 give a deterministic strip of height $O_{u_0}(s)$ for the imaginary part of the larger one, since $M\le s^{1+1/20}$. The strip exit bound gives displacement $o_{\Pr}(M)$ up to the stops. For the price itself use the clipping level $s f(x_0)/40$, because $400<L$. The uniform Green oscillation estimate gives a maximal increase of the clipped logarithm $o_{\Pr}(1)$. This uses the shrinking $b$ disk from N195 and conformal time change. The two lifts and the logarithms persist until the stops by the compact-band arguments of N191.

In the bounded case, uniformly up to the stops, the score minus $t$ differs from
\[
           \tfrac12\log\left|\frac{a_1a_2}{a_1(0)a_2(0)}\right|
\]
by $o(1)$, where the zero argument denotes the originally selected pair. Indeed the logarithmic changes are bounded and the derivatives in (1) of N195 tend to $1/2$ on this whole range. In the unbounded case the score minus $t$ is $\gamma\log|a_1/a_1(0)|+o_{\Pr}(1)$, by (2) of N195 and the estimate on the other height. On this range the order of the two labels is fixed. The score bound therefore implies that the bounded stopped holomorphic martingale
\[
       Q=\frac{a_1a_2}{s^2 A_1A_2}e^{-2u}
       \quad\text{or}\quad
       Q=\frac{a_1}{s A_1}e^{-u/\gamma}
\]
respectively has $|Q|\le1+o_{\Pr}(1)$ and starts at $1+o(1)$. The stopped bounds are deterministic for each fixed step. Hence $\mathbb E|Q_{\rm end}-1|^2\to0$ by taking expectations, and the maximal inequality gives uniform convergence along the path in probability. In particular neither smaller-modulus stop is reached with nonvanishing probability by the same product and difference bounds, also with the slight enlargement of the disk to the left of $x=0$ if needed. The larger-modulus and price stops have vanishing probability by the previous estimates.

In each step one can approach any point of the smaller concentric disk of radius $1/200$ with the same limits, by positive Brownian hitting probability of an arbitrarily small fixed neighborhood and then a diagonal choice. The logarithmic price at the new witness is at most the previous clipped upper value plus $o(1)$ in logarithm. A finite chain of steps with nondecreasing limiting real parts proves (2), since $f$ is nondecreasing. The argument also gives the limits in probability uniformly along the local stopped paths at every such witness. In particular a trajectory winding about a nearby point can be selected with all these estimates simultaneously, by using a tube making a transverse crossing.

There is a deterministic price bound on the corresponding smaller disks:
\[
                    \lambda_*(b(u))\le s f(x_0)/20 .                \tag{3}
\]
Otherwise a fixed-test strict excess at some point of the disk of radius $1/200$ reaches out to a fixed positive distance in the disk of radius $1/100$ by the maximum principle, as in N173 §5. Its encounter by Brownian motion has a positive probability bounded away from zero, by a winding tube around the violating point. This contradicts the maximal price estimate just proved. The small change from the centers $u_i$ to $u_0$ is absorbed in the radius margin.

## 2. Translation to the right

In the bounded case take the new center at a witness tending to a large positive integer $j$ and use the scale $s'=s\sqrt r\,e^j$. In the unbounded case use $s'=s e^{j/\gamma}$, keep $M'=M$ and use $u_{\rm old}=u_{\rm center}+\gamma u_{\rm new}$. In the bounded case use translation only. Let $j\to\infty$ sufficiently slowly. In the new coordinate, writing $s$ again for the new scale, we thus have, with probability tending to one on the motions specified just below,
\[
 \begin{array}{ll}
 a_1/s,\ a_2/s=\eta e^u+o(1)                   &\text{in the bounded case},\\
 a_1/s=\eta e^u+o(1),\quad a_2/M=\xi+o(1)      &\text{in the other case}.
 \end{array}                                                         \tag{4}
\]
Here in the first line each satisfies the assertion, and $\eta$ is a square root of $A_1A_2$ selected by a subsequence at the new center. In the second line $\eta=A_1,\xi=A_2$ and $M/s\to\infty$. At the center these estimates hold deterministically. In both cases $\lambda_*(b(0))=O(s)$. On compact disks (3) gives a bound $C_D s$ for the price. The deterministic bound follows by finite coverings for each fixed $j$ before the diagonal choice.

For clarity the following justifies the path version of (4) and the uniformity needed below. For each fixed compact disk run ordinary projected motion from the new center to its boundary. Start with $j$ so large that the inverse translation of this disk lies in $x>0$. Subdivide the path into exits of disks of radius $1/400$ in the old variable, stopping also at the prescribed outer boundary. For fixed $j$ and outer radius the probability of requiring more than $l$ steps tends to zero with $l$ by path continuity. The local estimates of §1 apply at a restarted witness of (2), since the proof was sequential and the centers can tend to any point in a compact set. To allow backward steps use the deterministic price bound (3) on a finite cover. More explicitly, the price bound at any restart is at most $0.06 s_{\rm old} f(x_{\rm restart})$ for all large indices. In §1 one may use clipping at $0.065 s_{\rm old} f(x_{\rm restart})$ and stop the price at $0.08 s_{\rm old} f(x_{\rm restart})$, still strictly below the smaller-height cutoff. No new deterministic price propagation is needed for these restarts. The height estimates thus propagate for each fixed number of steps in probability by the Markov property and compactness (a failure of uniformity would give a violating sequence of deterministic restarts). In the bounded case the relative difference tends to zero after the final $j\to\infty$ limit. The product stays close after normalization, so the choice of square root at the center persists along the path. Taking successively larger fixed disks and then a slow diagonal sequence proves (4). The estimates apply also to a chosen winding tube of positive probability inside any fixed larger disk.

## 3. Removing the other heights from the comparison range

Fix a disk $|u|\le D$. Inside a slightly larger disk choose a trajectory as in (4) containing a closed subpath winding about the full disk. This is possible by requiring a tube passing outside radius $D+1$ with a transverse crossing after one turn. On this surrounding path we have two actual joint heights with the indicated accuracy. The price bound and the value of $G_\sigma$ at the first height give, for fixed large $K'$,
\[
 \log^+\sup_{R+1<|t'|\le 2K's,\ \text{both marks}} |G_\sigma(t',b(u))|
                              \le C_D s+o_{K',D}(s).                \tag{5}
\]
Indeed integrate $H_\sigma$ over length $O_{K',D}(s)$ on the whole cone. The coefficient $C_D$ can be independent of $K'$ by N196. In the unbounded case this holds also up to $2K'M$ by (1)'s size bound. Each fixed-test bound extends to the enclosed bounded component by subharmonicity on the $u$-disk. Here $b(u)$ has no zero, and the two radial marks and the weight are retained. In particular any root in the test range has $|\Im a|\le C_D' s$ there, since for both signs the scattered value is minus the weighted plane. Increase $D$ in the construction if a margin is needed.

Fix a sufficiently large constant $K'$ compared with $e^{D+4}$ and $C_D'$. On the surrounding path every height $|a|\le 2K's$ satisfies
\[
                           |a|\le (1+o(1))s e^{\Re u}.              \tag{6}
\]
Indeed any violation by a fixed factor could be paired in the bounded case with one of the two witnesses, giving strictly larger normalized log product than the bound in (6) of N195. In the unbounded case pair it with the large witness. The score increases by $\gamma$ times the log of the violating factor up to $o(1)$, by Taylor expansion with bounded log changes. In both comparisons the new pair is available by the strict price control along the path. The constants and shifts in (6) of N195 are always subtracted using the witnessed pair at the **same** parameter. Specifically its score is $t_i+\Re u_{\rm old}+o(1)$, first for fixed $j,D$ and then diagonally. In the unbounded case no third label lies within $M/2\le|a|\le 2M$ on the path. Two distinct such labels would have score at least
\[
        \log M-p^{-1}\log 2-O(1),
\]
whereas that of the original smaller and larger label is at most $\log M-p^{-1}\log 2-\tfrac12\log(M/s_{\rm old})+O(1)$. The difference tends to infinity before the fixed translation is sent to infinity. These comparisons include all multiplicities on regular projections; paths may be taken to avoid their countable exceptional values.

There is no root at $|a|=K's$ inside the surrounded region. Otherwise run Brownian motion in $u$ from the violating point, lifting such a root until it has moved a distance $K's/4$ or made contact with the surrounding path. The strip from (5) bounds the former probability by less than $1/2$ by increasing $K'$ once. The latter event without that displacement contradicts (6). The lift persists until such a stop by compact normalization and the finite cover, including by starting directly on a normalized branch. One can use the boundary of the bounded component of the path complement containing the disk. This yields (6) throughout $|u|\le D$ for every height below $K's$, by the maximum principle applied to $a e^{-u}$ on the normalized curve. Escape through zero is immaterial to a positive maximum. Equivalently take any strictly larger violating level and the compact superlevel above it on the bounded component closure.

In the unbounded case a similar argument gives a single graph near $M$. First exclude the circles of radii $3M/4,5M/4$ inside by the same displacement test with displacement $M/10$, since $M/s\to\infty$ and the path contains no root in this band except the one close to $M\xi$. The roots in the intervening annulus then form a proper finite divisor, of degree one by a regular boundary point on the path and properness across it. Each chamber point has the same degree by connectedness; approximate a regular boundary contact from inside and use compact normalization to see the degree there. The maximum principle applied to $a/M-\xi$ now gives the uniform convergence in (1).

## 4. The smaller divisor

One may increase $K'$ at each fixed disk and make it tend to infinity sufficiently slowly. For the small cluster the bound (6) is exactly the normal upper bound used in N169. The proof there applies with the following restriction: on a chosen larger fixed disk count only heights below the separating cutoff $K's$, taking the cutoff beyond all of the finitely many trial bounds. No tracked height in this part can reach that cutoff. The initial cost (C) for each fixed test cone of size $Cs$ holds with a common constant by N196, specifically $w_{C_0s}(Cs)\le KC_0s+o_C(s)$, for fixed $C_0$ bounding the new center price divided by $s$. All profile estimates are on the full cone, without any cutoff in modes. The Brownian argument and the hitting of all the trial lines in N169 use only the upper bound on the tracked roots. Thus the part of this selected cluster above $s^{1/2}$ is a finite positive-degree proper divisor over every fixed disk for sufficiently large indices, with all its heights satisfying (4)'s smaller asymptotic uniformly. On successive disks its germ at the center is unchanged since the intervening fixed multiples of $s$ are excluded by (6) with the larger cutoff. The proof in N171 applies to this divisor. It has degree one on the full radial cover.

In the bounded case this contradicts the two distinct labels there, also when a selected center is a collision counted with multiplicity. In the unbounded case it gives the remaining simple graph asserted in (1). The proof does not claim that the mere existence of two real ovals gives the original controlled pair, or that two large graphs of different orders have already been eliminated.
