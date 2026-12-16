# NUP52-05. Near-complete terminal coverage for the last endpoint of a shortest marked return

Take an actual shortest forward return of N369 in the finite expanding alternative. Write $w_0,\dots,w_m=y$ for centered angular coordinates, $a_i=\psi(\xi_i e^{iw_i})$ for physical positions, and use both genuine ordinary marks. Work at a typical observed path as in N371, N392, N394 and N361. Let $Z$ include the N347 state, including the marks and the independent tests. Fix any sufficiently small regular buffered neighborhood of the observed terminal state with the required pivots.

For every fixed $B>0$, at all sufficiently small $r$, put
\[
                      \delta_B(r)=\exp\{-B/(r\log(1/r))\}.
\]
The following assertions hold for **arbitrary** shortest forward length $m$.

1. Except for a set of length $\le\delta_B(r)$ in $[-2r,2r]$, almost every final projection angle in this segment admits an actual terminal path of this length with both ordinary marks in the given neighborhood and every other angular slot at distance $\le C r$ from its respective center. The whole terminal state can be required to lie in the given neighborhood.
2. On the angular region $|y|<3r$, $\Im y>\delta_B(r)$, the intrinsic last-slot determination, its independent tests and the ordinary mark at this slot have uniformly vanishing displacement from their terminal values. There is no assertion here of an unramified projection of the other slots over this region.

Fixed finite enlargements of these angle intervals are allowed. The rate concerns *actual* terminal occurrences. In particular an angular set missing a specified such occurrence is much thinner at these typical points than every fixed power of the distance. The constants need not be uniform as a genuine ordinary mark approaches the omitted continuum.

## 1. Trial from the upper strip

Let $H=r^4$. On $|\Re y|<10r$, $H/10<\Im y<10r$ there is the canonical ordinary graph of all slots with the two marks, by N392 and N394 at the original input and inversion over $y$, using fixed enlarged caps first. Its full state converges uniformly to the stated limit. At the starts $y=t+iH$ with $|t|\le 6r$, $|\Re w_i|\le C_1 r$, and the true forward order persists. Start ordinary Brownian motion over $y$ on this graph and continue on its actual simultaneous normalization, using the stops of N369 §1. Stop also if $|\Re y-t|\ge r$, $\Im y\ge2H$ or $|\Re w_i|\ge (C_1+1)r$. Up to these stops
\[
                 0<\Im w_i\le\lambda^{i-m}\Im y\le2H .
\]
By N369 §1 an earlier true death with $y$ still ordinary has probability zero. This uses both initial genuine marks, the absence of shorter returns and the full individual states. No assertion about all real or complex projection ends is used.

The probability of exiting any of the horizontal position limits is $\le C e^{-cr/H}$ by completing each angular trajectory and projecting to its planar clock. Indeed a planar Brownian motion confined to a strip of width $2H$ has probability bounded strictly below one of advancing by horizontal displacement $H$ from any current position before strip exit, by scaling and the one-dimensional exit estimates. Iterate at the successive displacements.

Until the stops every physical slot is confined to the image of a fixed angular box of width $O(r)$ and height $2H$. By NUP52-01 §1 each such image has area $o(r)$, a statement at the original typical angles. Use the common maximum area $E_r=o(r)$. This also holds if needed with fixed small open enlargements before intersecting the physical state balls. N347 gives (1) of NUP52-04 with precisely these physical drivers. Each is conformally time-changed planar motion on ordinary pieces. N369 ensures existence up to the true stops. Choose fixed smaller and larger state balls and apply NUP52-04 to leave the smaller one, staying within the regular larger ball. The probability of a state exception is bounded by
\[
                C\exp\{-c/(E_r\log(1/E_r))\}\le\delta_L(r)
\]
for **every** fixed $L$ eventually, since
$E_r\log(1/E_r)/(r\log(1/r))\to0$. Together with the horizontal exceptions, this leaves only a true simultaneous death or the top exit $\Im y=2H$. This is uniform in all of the starts. In using smaller and smaller tolerance balls, first fix the ball and then let $r$ tend to zero.

## 2. Terminal histories

The density of real exits on $[t-H/2,t+H/2]$ from $t+iH$ before reaching height $2H$ or the sides $|\Re y-t|=r$ is at least $c/H$ for small $r$. For instance one can first impose nearer sides at distance $2H$ and scale the fixed rectangle. Complete the projected motion after any earlier stop. Every true exit except for the preceding exceptions has the claimed terminal history: the earlier slots all die by order, the ordinary marks stay in their compact buffers, and the states have finite limiting values by bounded martingale localization. A shortening-invariant existence test for this type of history and open endpoint restrictions is an angle test up to null sets by N361, and holds with the same meaning from these ordinary starts. Thus the missing angular length on the interval is $\le C H\delta_L(r)$. Cover the required interval with $O(r/H)$ such intervals and increase $L$ first. This proves the first assertion.

## 3. Intrinsic state on the last slot

For any $z$ of horizontal coordinate $t$ and height $h\le H/2$ with $h>\delta_B(r)$, a connected compact superlevel set joining $z$ to distance $h/8$ is hit by the free motion from $t+iH$ before the top or sides with probability at least $c(h/H)^C$. To see this, use a chain of disks halving the height, starting with a disk about $t+iH$ and aiming for a small disk close to the compactum. The required number is $O(1+\log(H/h))$, with constant success probability at each step. At the final scale a planar Brownian path in a fixed annulus can be forced with a fixed positive probability to separate the inner circle from the outer circle by a loop. This is the separating-path estimate used in N365 §4 and N380. It forces a hit for every such connected crossing. The chain and last loop fit between the sides, below the top and above the real axis.

Apply the estimate first to the physical position at $y$ on the full angular domain. A fixed excessive displacement at $z$ would give such a superlevel crossing at a smaller fixed threshold by the maximum principle, while the probability of meeting it is $\le\delta_L(r)$ by §1. More explicitly one may use a real part after a norming scalar functional and the component of a strict superlevel in the small disk, taking its closure at a still smaller threshold. Choose $L$ greater than the exponent needed for the lower hitting bound. Apply this argument with enlarged $B$ and angular width, so the whole requested region and the small disks used at every point lie in the buffered physical chart. Where a projected path might leave that chart, the physical exit itself is already a charged exception.

The intrinsic $y$ data are defined holomorphically in this component by the argument of N376 §1, with fixed anchor choice and continuation from the upper strip. In particular any path remaining in the physical buffer has that same determination. The preceding superlevel argument, with scalar norming functionals if necessary, now applies to the independent data in this chart. They are genuine state coordinates up to the exceptions, uniformly over all the starts. This gives the claimed small displacement for them too. The genuine ordinary mark persists there by its regular scalar pivot and both equations by analytic uniqueness from the upper strip. The part at heights above $H/2$ is already on the canonical graph. This proves the second assertion.

Here the restriction to the last projection is material. For an input-slot trial the other heights have a *lower* rather than an upper bound in terms of that trial height. For the last projection an earlier proper dying block would be a shorter return and its probability is zero, whereas for a longer word with an earlier ordinary return such a block may be genuine. The estimate does not transfer to a moving ordinary mark with its pivot and buffer degenerating.
