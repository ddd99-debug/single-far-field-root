# NCY43-20. The remaining angular transitions would be nonatomic in the reverse direction

Under N297, NCY43-17, NCY43-19 and the subpower-height conclusion of N321, take a fixed finite directed low chain with direct pole leaves over its initial and final vertices. Let $\xi$ be the initial disk angle and $\eta$ the final one. Use the common terminal law restricted to this event and any countable ordinary restarts. Then
\[
 \Pr\big\{c_\infty-a_\infty\notin (\pi i/(2k))\mathbb Z,\
           \Pr(\{\xi\}\mid\eta)>0\big\}=0 .                         \tag{1}
\]
The inner notation means the mass of the current initial angle under the regular conditional distribution of that angle given the final angle. This conclusion includes any countable-to-one angular relation in reverse on measurable restrictions of positive mass. The forward multivalued relation already has finite fibers, which alone does not ensure (1) applies to all paths.

## Proof

First the negative log depth at the initial vertex satisfies $b/\log W\to\infty$. In fact when the real width $W$ is large, some earlier position has $|A|\ge W/2$. At that position $\log |A|$ is little-oh of the current negative log depth, by the global height order zero in N321 and the definition of the envelope of NNT42. This proves the assertion for its running maximum. The same estimate holds at the final vertex by the log-height ratios of NCY43-08 and at all preceding vertices by expansion. It does not require that the current modulus of a pole stay comparable with the running width.

Under the input law every terminal angle of every finite output selection belongs to a finite list determined by the initial angle a.s., by N293 §3 and its restart convention. This remains true after restrictions absolutely continuous with respect to that law. In the joint law of $\xi,\eta$ restrict to the atomic part in the reverse direction. This is measurable: the atom weight is the limit of the conditional mass in the successive $1/n$ disks about $\xi$. At almost every such pair, the conditional common path law is absolutely continuous relative to **both** the $P_\xi(x)$ and the $P_\eta(x_m)$ transform on the actual lifted diagram. Indeed the two projections are dominated by the corresponding Poisson mixtures as in N297 §3; conditioning first by one angle gives absolute continuity at that angle, and then conditioning on a positive atom of the other retains it. The forward conditional mass is positive a.s. by the finite list. Countable chart choices and ordinary restarts are harmless. The same argument applies to each retained sibling path in NCY43-19 with that same endpoint tuple. One may work on the finite diagram carrying all siblings, using the transfer of N297, or select a sibling from its finitely many ordinary germs and repeat the argument for that path. In both cases the joint law of the endpoint pair on the indicated restriction is unchanged. Thus the compact-prefix likelihood comparison gives
\[
                  0<\lim \frac{P_\eta(x_m)}{P_\xi(x)}<\infty
\]
simultaneously for all the retained paths. This comparison only concerns these conditional laws, not the unconditional two Poisson mixtures.

Put $B_i=\log(1/t(x_i))$ for the instantaneous depth logarithm. Under a single-angle Poisson transform the Cayley estimates of NCY43-03 give
\[
          |x_i-\xi_i|\le t(x_i)(1+B_i)^{O(1)},\qquad
          \log P_{\xi_i}(x_i)=B_i+O(\log(2+B_i)).
\]
These follow on the dominated paths for the endpoint slots. Also $B_i=b_i+O(\log(2+b_i))$ from the running-depth estimate. Consequently $b-b_m=O(\log(2+b))$ on the common part, and all intermediate depths satisfy the same comparison by expansion. The finitely many retained sibling paths satisfy (1) of NCY43-19 simultaneously. The lattice test there proves (1) here.

## Consequences and limitation

On a positive tilted event with nonlattice displacement between two pole-bearing positions the conditional law of the predecessor angle given the successor angle is thus nonatomic. In particular there is no loss of precision merely from countably many inverse choices. The same test applied to any measurable relation of countable reverse multiplicity holds on its restricted event, since a countably supported conditional probability consists of atoms a.s. Moreover on the event where all finite directed transitions between pole-bearing positions have countably many possible initial angles given their final angle, N299 applies and rules out $\mu\ne0$.

Without such an assumption, if $\mu\ne0$, take the successive pole-bearing positions of N299. The chain uses countably many finite choices. Since a translate of the lattice has finite intersection with the bounded set of terminal physical points and every such typical point has at most two angles by N297, some finite transition has nonlattice displacement on a positive event. Thus some **actual** finite angular chain as above must have a nonatomic inverse conditional law. In such a chain at least one individual low step must itself have a nonatomic reverse part on a positive restriction: otherwise the full law would be supported on the composition of countably many inverse choices at each step. For this last assertion the sets of conditional atoms are measurable relations, and the choices can also be enumerated measurably by taking atoms of mass at least $1/j$ in angular order for each $j$.

One must not conclude that countably many ordinary inverse **germs at each interior point** supply countably many terminal preimages of a fixed angular value. The terminal limit of a fixed inverse germ can depend on the whole conditioned future in that projection. Only the finite forward angular lists were justified by N293. This distinction is exactly where (1) stops. Neither a general lattice theorem nor elimination of $\mu\ne0$ follows at this point.