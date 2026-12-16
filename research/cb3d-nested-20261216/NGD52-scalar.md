# NGD52-6. Countertest to retaining only the rapid-return bound and the two-extreme chronology

This tests a possible passage from NGD52-4 and NEE51-3 to the first moment for arbitrary $P$. The obstruction already occurs for ordinary scalar Brownian motion killed according to observed stops. It is **not** a model of the true coupled holomorphic derivatives, primitive and walls.

Use $P=70$, the notation of NEE51-2, $r=1$ and $z(0)=1$. Let $R$ be its running absolute modulus. Divide the trajectory into stages from first $R=s_j=2^j$ to first $R=2s_j$. Start the stage with the currently reached sign. Count a crossing when the opposite sign reaches magnitude $s_j/2$, changing the current sign at that time, and so on. A stage with $j\equiv0\bmod4$ is required to have exactly one crossing. Any other stage is allowed zero or one. Kill at the second crossing or on first $R=2s_j$ without a mandatory crossing. No future conditioning or revival is involved.

First, on every live trajectory the two-price criterion $x\ge 1/(P-1)$ holds. At the start of a mandatory stage of radius $s$ one budget is at least $s$. After the first crossing of that stage the other is at least
\[
                       \frac{P/2-2}{P-1}s.
\]
Both budgets are nondecreasing, and up to the first crossing in the next mandatory stage we have $R\le32s$. This suffices since $P/2-2=33$. Before the first mandatory crossing both seeds suffice.

Second, fix any $u\ge1$. While $u\le R\le(1+\eta)u$ with $0<\eta<1$, there are at most two consecutive dyadic stages, taking common endpoints once. In each such stage $u\ge s_j/2$. The values $+u,-u$ can alternate at most once within that stage, since once the sign opposite to the start reaches $s_j/2$ the original sign cannot reach $s_j/2$ again on a live trajectory. Even counting a possible alternation between the two stages gives at most three. In particular, for **every** such fixed-level test starting before the absolute ceiling has first been exceeded, the bound for $M\ge4$ alternating strokes is identically zero. This beats any superexponential upper for sufficiently large $M$, including conditionally at a first hit or later live stopping time. Here a stage-end killing is regarded as a failure.

Finally, starting at $s_j$ in the current orientation, the chance of a first crossing before exit is $1/(2+1/2)=2/5$. From that crossing the chance of a return before exit is $(2-1/2)/(2+1/2)=3/5$. Hence the probabilities of exactly one crossing and of at most one are $4/25$ and $19/25$ respectively. By the strong Markov property the probability of surviving $m$ complete blocks of four stages is
\[
                  \left(\frac4{25}\left(\frac{19}{25}\right)^3\right)^m.
\]
The base exceeds $1/16$, so the stopped running maximum has infinite first moment. It has a finite positive fractional moment by the same geometric upper bound and the trivial ceiling $16^{m+1}$ on a path dying in block $m+1$.

Thus a universal first-moment result for arbitrary finite $P$ cannot come by only replacing the large-$M$ cost in NGD52-4 with an even stronger one and retaining the scalar price barrier. Additional information such as the actual depth increment on individual switches, the simultaneous primitive cost or a bound on the price is required. The example makes no claim concerning their joint realizability.
