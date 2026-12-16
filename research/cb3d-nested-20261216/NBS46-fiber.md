# NBS46-1. An ordinary-kernel bound on actual joint fibers, without a lower price

Use the one-sheet disk and the reduced charged normalization $S$ in NLT43-1. All Green functions are normalized by $-\Delta G=2\pi\delta_{\rm pole}$. Write $x,y$ for the two projected disk coordinates, never zero at an ordinary point. In the applications requiring unique ordinary marks assume $L\Subset K^\circ$ or the ordinary uniqueness and terminal list conclusion of NLT43-4. There is then a measurable set $M$ of input angles admitting an ordinary output, with one output $Y(\xi)\in\mathbb D$ there, up to length null sets. In the other projection use the same data by exchange. No global labeling at positive depth and no finite total tie mass are assumed.

Take any measurable $E$ on the circle with the following two properties, modulo length and terminal null sets.

* $E$ is disjoint from $M$.
* Along joint terminal paths the two endpoint indicators of $E$ agree. The requirement is for the genuine terminal laws on every charged component, including joint departures of price zero in both directions.

Work with
\[
 u=P1_E,\qquad T_E(x)=P\big(1_M(\xi)\,u(Y(\xi))\big)(x).
\]
Here and below $P$ is the probability Poisson extension in the disk. On $S$ put $H(z)$ equal to the probability of a joint terminal departure with both endpoints in $E$, starting at $z$. Then, on the whole disk away from the pole, with normalized fiber multiplicities,
\[
 0\le \sum_{z:\,x(z)=x_0}\{u(y(z))-H(z)\}\ \le\ T_E(x_0).           \tag{1}
\]
The same estimate holds in reverse. In particular
\[
   \sum_{z:\,x(z)=x_0} (u(y(z))-u(x_0))_+\le T_E(x_0).
                                                                    \tag{2}
\]
The right side is one ordinary kernel, with no factor for the number of walls, ties, or the number of small-price sheets.

If $I$ is **inaccessible**, meaning almost surely no coordinate on any of the charged components terminates at an angle in $I$, then (1) with $H=0$ holds also for any bounded nonnegative angular datum $f$ supported on $I$ and $u=Pf$. In this case there is a pointwise measure inequality
\[
 \sum_{z:\,x(z)=x_0} P_\eta(y(z))
       \ \le\ \int_M P_\xi(x_0)P_\eta(Y(\xi))\,\frac{d\theta_\xi}{2\pi}
                 \quad\text{for a.e. }\eta\in I,                    \tag{3}
\]
where $P_\eta(p)=(1-|p|^2)/|\eta-p|^2$. The null set can be chosen independently of $x_0$.

## Proof

The limits, uniqueness and measurability of ordinary outputs are NLT43-4, with the null-set transfer of NLT43-1 §2 or its compact-source version in NLT43-2 and NLT43-6. For specificity choose a countable exhaustion of positive compact sources meeting each component. On a given charged component the probability of an invariant terminal exceptional event is a nonnegative harmonic function of the start. If it vanishes almost surely from one positive restriction there it vanishes at every start by strict positivity of any nonzero such function. This deals in particular with events invisible to positive-price lists, if their nullity has been checked under the actual terminal law. Circle endpoints from any fixed start have absolutely continuous laws by projected Brownian completion. These observations also apply to the countable comparisons used below.

Each bounded harmonic function $u(y)$ on the disk stays a bounded martingale along projected motion stopped at the genuine lifetime. Its terminal value is $1_E$ on $y$-circle departures and $u(y_*)$ at interior $y$ outputs. Subtracting the terminal event defining $H$ leaves exactly the nonnegative harmonic function
\[
                u(y)-H=\mathbb E_z[1_{\{x\ {\rm ordinary}\}}u(Y(\xi))],
                                                                    \tag{4}
\]
where $x$ ordinary means $x$ dies on the circle and $y$ is interior. The other $y$-circle departures have zero datum by assumption. Likewise $H\le u(x)$.

To sum (4) start a common Brownian motion from an ordinary $x_0$ in the disk, avoiding all interior projected critical and intersection values. Use any finite subset of the inverse germs at $x_0$ and lift the motion on each until its lifetime; continue the projected motion to the circle after earlier deaths. The lifts have the correct laws up to conformal time change. They are unique on ordinary subintervals by local inversion, and stop if the actual inverse path escapes. Polarity removes the countably many interior exceptional values. On the event of a terminal $x$-circle departure on a given lift the projected motion reaches the ordinary disk exit without any prolongation in that coordinate. Hence all such lifts use the same angular input. Almost surely there is at most one **ordinary** departure among the selected lifts. In fact at that input there is a unique ordinary position by NLT43-4. Two distinct lifts cannot arrive at the same interior position by the holomorphic difference test on their fiber product over the projected motion, as in NLT43-1 §2. The difference is not identically zero for distinct reduced germs, and a bounded time-changed complex Brownian motion cannot tend to zero through a finite clock without hitting that polar point. An infinite clock is impossible while bounded. This proof works directly at any fixed ordinary start and for every finite subset.

Consequently the sum of the indicators in (4) on this one path is bounded by $1_M$ at the common disk exit. Taking expectations gives (1) on finite subsets, then on the whole countable ordinary fiber. To include critical or intersection values, take any finite collection of local inverse disks about points of the normalized fiber, regularize the base and pass to the limit. Each is a finite local projection, and continuity of the nonnegative harmonic summands preserves its count with multiplicity. This proves (1), and $H\le u(x)$ proves (2).

For an inaccessible set both lifted circle claims are empty, so the proof gives (1) with $H=0$ for arbitrary bounded nonnegative $f$ supported there. Disintegrate against $f$ to obtain (3). Uniformity in $x_0$ follows by first using a countable dense set of regular bases, including the condition that the right density with $P_\xi(x_0)$ replaced by 1 be integrable for the given $\eta$. This latter condition holds almost everywhere by Fubini. The right side then varies continuously in $x_0$ on interior compacta. Approximate any chosen finite system of local test charts, including collisions, to obtain the whole claim as above.

## Direct geometric consequences and limitation

If $|I|>0$, take $u=P1_I$. For almost every $\eta\in I$ one has $T_I(x)\to0$ on each Stolz cone at $\eta$ by its bounded boundary datum supported on $M$. Since $u(y)\ge (|I|/(4\pi))(1-|y|)$, every opposite position tends to the circle there, uniformly over **all** roots. In fact
\[
               \sum_{z:\,x(z)=x} (1-|y(z)|)\longrightarrow0
\]
on those cones. This covers transient germs too, with no finiteness assumption on their total number. In a sufficiently high $u$-region of the opposite disk there is at most one such position over any $x$, by (1) and $T_I\le1$. If $E$ is only invariant, the same vanishing estimate is available for the excess in (2) at almost every input outside $M\cup E$.

The joint probability $H$ in (1) is not zero on a genuinely communicating invariant set. Dropping it in that case would amount to ignoring the possibly diffuse system that the estimate is meant to test. The argument itself uses analytic projections and actual ordinary uniqueness; the two-plane and maximality assumptions enter in the underlying one-sheet and uniqueness results, not in a formal auxiliary incident field.
