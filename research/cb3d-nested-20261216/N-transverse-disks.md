# N345. Uniform expanding chart disks at every regular transverse incidence

Use N341, with fixed smaller state neighborhoods leaving interior buffers for its arguments. Put $d_a=\operatorname{dist}(a,L)$, $d_c=\operatorname{dist}(c,L)$, $D_0=\max(d_a,d_c)$, and write $X=\phi(a),Y=\phi(c)$ for the two disk charts. Use the disk hyperbolic metric of curvature $-1$.

There is a fixed $\gamma>0$ such that whenever $D_0$ is sufficiently small:

1. Each projection can be used as a driver on the **full hyperbolic disk** of radius $\gamma\log(1/D_0)$ about its current center. The genuine other projection, the marks, anchor traces, analytic memories on smaller charts and equation (1) of N341 continue holomorphically there on this lift. Displacements of the physical coordinates and all these states are at most $O(D_0^\gamma)$ after decreasing $\gamma$. Neither projection is ramified there.
2. In particular the local velocity at the center satisfies
\[
       \left|\frac{1-|X|^2}{1-|Y|^2}\left|\frac{dY}{dX}\right|-1\right|
                                                     \le C D_0^\gamma .       \tag{1}
\]
In the normalized coordinates carrying the two centers to zero the germs, after a phase choice, differ from the identity by $O(D_0^\gamma)$ on every fixed compact subdisk with all fixed derivatives.

No a.e. assertion is needed for this result. The determinants must be bounded off zero as in the indicated regular state neighborhood. In particular a strictly positive lower bound on a denominator depending on a pole has not been assumed.

## 1. Probability of a fixed-state loss

Work first with the $Y$ projection and true single anchor input $G(c)$. Recall the three controls of N341. Until exiting an outer buffered state neighborhood the lift is locally a holomorphic graph over $c$ by the first control there, and also over $a$ by the second. A zero derivative in one projection on the normalized simultaneous germ would contradict the graph over that projection. Indeed the ODE with the true analytic driver factors the whole state through that projection by local analytic uniqueness. If $Y$ stays on a compact ordinary subdisk, there is no earlier failure with states still in the inner buffers. This follows by local continuation, the true $G$ on that subdisk, and N341 (3), keeping the other slot ordinary. One may use successive compact exhaustions in the state balls. For Brownian continuations, convergence of the states up to finite clock cutoffs follows also by the bounded stochastic integrals below.

Start ordinary planar Brownian motion at $Y$ and lift, stopping before a state displacement $\varepsilon=D_0^{1/4}$ or loss of an ordinary projection, as well as on any earlier exit of an interior chart disk under consideration. Both $a,c$ are time-changed planar Brownian motions. In **each** of these two physical clocks, the probability of reaching displacement $D_0^{1/2}$ before hitting $L$ is $O(D_0^\beta)$ for a uniform $\beta>0$. Indeed $L$ is connected and crosses every intermediate annulus at scales between $2D_0$ and $D_0^{1/2}/4$ at these centers. A Brownian path crossing an annulus of fixed large ratio has probability bounded below of winding in a loop separating the inner from the outer circle, hence hitting $L$. One obtains the loop by following a fixed crossing tube with a translated return across the first passage, using scaling and the Markov property as in N311. Take disjoint annuli. The same estimate with fixed outer radius gives $1-|X|,1-|Y|\le C D_0^{\beta_0}$ for some $\beta_0>0$, by applying harmonic comparison to the Green function in a small fixed neighborhood bounded away from the pole. The physical estimate holds also if the projected motion stops earlier, by completing it for the comparison.

The chance of using more than $D_0^{3/4}$ clock before leaving a disk of radius $D_0^{1/2}$ is $O(D_0^{1/4})$ by the mean exit time. With both clock cutoffs imposed all state variables have total expected squared maximal increments $O(D_0^{3/4})$ by driver 3 of N341. Indeed their holomorphic differentials are bounded linear combinations of $da,dc$ in the fixed state ball, also in area norms of the memory functions. There is no Itô correction because the two controls are holomorphic in the same parameter, hence have zero complex bilinear quadratic variations with each other. For finitely many larger buffer needs take the working area disks slightly larger and bound derivatives on inner tests by mean inequalities. This is a local stochastic integral bound with stopping, not a deterministic bound by pathlength. The union of the exceptional probabilities shows for some $\alpha>0$
\[
 \Pr\{\text{state displacement }\ge\varepsilon
                     \text{ before exit of the interior test disk}\}
                                               \le C D_0^\alpha .              \tag{2}
\]
Since $Y$ is then interior, N341 prevents any first loss of the other projection with the states still in the buffers. Smaller fixed initial neighborhoods can be used to allow the state threshold in (2). The same proof applies with $X$ first.

## 2. Full disks from the true driver

In normalized disk coordinates $v=(Y'-Y)/(1-\overline Y Y')$ choose $R=\gamma_1\log(1/D_0)$ for $\gamma_1<\min(\alpha,\beta_0)/4$. Use the disk of hyperbolic radius $R+3$ as the interior test disk in (2). For small $D_0$ this disk remains in the outer chart annulus, avoiding the pole and the anchor, by the bound with $\beta_0$. Thus
\[
                           (c(Y'),G(c(Y')))
\]
is single-valued holomorphic on the **entire test disk**, using continuation of the initial determination. If a physical local chart is left while the projection still remains in this disk, that is already a state loss for (2); the independent true driver nevertheless remains defined on this disk. To ensure the anchor determination, take the anchor at fixed positive Green height, or transport to it once as in N341. All statements on the disk use the one-sheet profile with at most sign ambiguity.

This driver has displacement $O(\varepsilon)$ on the concentric disk of radius $R+1$. Otherwise one scalar difference from the initial value at some point has modulus $>2\varepsilon$ (with a fixed harmless norm factor). The component where its modulus exceeds $\varepsilon$ must run up to the boundary of the larger disk by the maximum principle. If the point is at normalized Euclidean distance $r$ from 0, it is possible to go out a fixed multiple of $1-r$ around that point inside the larger disk. From 0 the probability to reach a much smaller concentric Euclidean ball around the point before leaving the larger disk is at least $c(1-r)$. For example use its positive Green function with pole at the point, bounded above by a constant on the small circle, and at least $c(1-r)$ at 0. For $r$ near zero use a fixed small circle or start inside. A Brownian loop with a fixed positive probability in the intervening annulus must then meet the connected superlevel crossing. Thus the probability of driver displacement $>\varepsilon$ is at least $c e^{-R}$, contradicting (2) with $\gamma_1<\alpha$. One may apply (2) with fixed constant changes of threshold throughout.

Cauchy on fixed hyperbolic disks gives driver variation along each hyperbolic radius out to $R$ at most $C(1+R)\varepsilon$. Solve driver 1 of N341 along those radii from the true state. The entire solution remains in a fixed larger buffered state ball with displacement at most that same bound up to a fixed factor. It stays genuine by N341 and analytic continuation. The resulting state depends holomorphically on the endpoint: one may solve along straight radii in the normalized coordinate by analytic dependence of the ODE, or use the local analytic elements along nearby homotopic radial paths. This gives the full disk asserted. The opposite direction uses driver 2. Decrease the final exponent to absorb $1+R$.

Finally Schwarz on the normalized disks of Euclidean radius $\tanh(R/2)$ gives (1) in each direction since the two differentials are inverse at the center. For a normalized self-map of the unit disk fixing zero with derivative $1-O(e^{-R})$ made nonnegative by a rotation, apply Schwarz–Pick to its quotient by the argument on compact disks. Rescale the domain by $\tanh(R/2)$ first. The limit estimate with derivatives follows by Cauchy.

The radii here are logarithmic in the inverse **physical** distance. A universal power comparison of physical distance with disk depth in the direction needed to replace these radii by a fixed multiple of log inverse disk depth has not been proved.
