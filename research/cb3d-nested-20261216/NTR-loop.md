# N-TR. Recurrent continuation with two healthy endpoint charts

Provisional research lemma. This is a restriction on a maximal continuation argument, not a solution of the nested scattering problem. The characteristic coefficients and the Riemann kernel are those of R2437 §1. The stochastic setup is N09 and NBM-1. The argument below needs no compactness of normalized profiles.

## Setting

Write $s=\rho+iz$, $t=\rho-iz$ in the complexified axial problem. Use $Y=\sqrt{\rho}\,(U,\overline U)$ on the relevant complex determinations, so
\[
 Y_{st}=V(s+t)Y,\qquad V(u)=-\tfrac14(k^2+u^{-2}).
\]
Take a connected regular Riemann surface of continuation with holomorphic projections $a,b,c$, and two marked root germs $Y(a,b)=Y(a,c)=0$. Use local coordinate $s=a$. It suffices along the continuation that both local solution germs persist, with pressures $P=Y_t(a,b)$ and $Q=Y_t(a,c)$, not that any particular joining tube persists. Start Brownian motion on the covering surface, killed at its lifetime. All clocks are those of real parts. The conclusion concerns trajectories where the $a$ clock is infinite, and both $b,c$ clocks finite.

A **return chart** consists of a compact sufficiently small set of starting triples $(a_0,b_0,c_0)$ with $b_0\ne c_0$ and $-a_0$ different from both. At such a return require an initial single analytic determination $Y_0(t)$ connecting the two root germs on a simple compact arc $\gamma$ from $b_0$ to $c_0$ avoiding $-a_0$, with nonzero profile. The arc may be chosen polygonal with straight initial and terminal segments, furnished with open complex neighborhoods of analyticity. Use arcs varying only by adjusting the endpoints of a fixed such arc. Require two fixed-size disks around the endpoints on which the corresponding germs are holomorphic, meeting the arc only at its end segments. No upper bound on the analytic function anywhere is imposed. A countable choice of rational charts and smaller radii suffices with these hypotheses. Different markings can be treated this way only if they actually lie on such a single determination.

**Claim.** Almost surely the indicated infinite-clock event has no arbitrarily late visits to one such return chart, where visits may be tested at stopping times within the open regular charts. More generally the argument applies to stopping times chosen without advance knowledge of the later path.

## Two endpoint experiments

Fix the starting germs and use $t_0=b_0$ or $c_0$. Write $R(a,T;s,t)$ for the Riemann kernel in R2437 §1. Take $T$ fixed, sufficiently far from the reflected compact configurations and the bounded experiment paths below. Initially define
\[
 F(a)=\int_\gamma R(a,T;a_0,t)Y'_0(t)\,dt.
\]
For $a$ near $a_0$, let $s$ run on a local path from $a_0$ to $a$. Since $R_{st}=V(s+t)R$ and $R=1$ at $s=a$, one has
\[
 F(a)=\int_{a_0}^{a} R(a,T;s,b(s))P(s)\,db(s)
      -\int_{a_0}^{a} R(a,T;s,c(s))Q(s)\,dc(s).                 \tag{1}
\]
In fact, differentiating $\int_{b(s)}^{c(s)}R(a,T;s,t)Y_t(s,t)\,dt$ gives only moving endpoint terms. The internal integrand becomes $\partial_t(R_sY)$ with zero boundary contribution. At $s=a$ the integral vanishes. This calculation is local and then (1) continues analytically.

Choose $r>0$ small compared with the fixed analytic radii and the separations, uniformly after shrinking the starting chart. Near $-t_0$ the kernel at $s=a_0$ has on the incoming determination the form
\[
 H(a,t)+K(a,t)\log(a+t),\qquad K(-t_0,t_0)\ne 0 .
\]
Indeed $1+\zeta=(a+t)(T+a_0)/((a+T)(a_0+t))$ in R2437. Continue from $a_0$ through the complement of $-\gamma$, approaching $-t_0$ opposite the reflected end segment, and use the R2437 logarithmic calculation. The part of the integral on the rest of the arc extends holomorphically through this endpoint. For the end segment shrink the local disk first, then $r$. Splitting the logarithm integral at $t=-a$, or integrating by parts with primitive $\int_{-a}^t K(a,v)Y'_0(v)\,dv$, shows that two determinations of $F$ differing by one turn have difference up to sign
\[
 G_{t_0}(a)=2\pi i\int_{t_0}^{-a}K(a,t)Y'_0(t)\,dt .           \tag{2}
\]
The difference is holomorphic on $|a+t_0|<4r$. Integration by parts now shows
\[
 G_{t_0}(-u)/(2\pi i)=K(-u,u)Y_0(u)
   -\int_{t_0}^{u} K_t(-u,t)Y_0(t)\,dt .
\]
By taking $r$ small the last term has supremum norm at most half the lower bound of $|K(-u,u)|$ times the supremum of $|Y_0|$ on any concentric disk of radius at most $2r$. This is the local inverse estimate.

For each endpoint cover $r\le |a+t_0|\le 2r$ by finitely many small closed disks, with nested larger open disks. On each disk both determinations above can be reached by two fixed simple paths beginning along the indicated incoming approach, keeping distance at least $r/2$ from both reflected roots. Inside the punctured local disk use an inward spiral in place of a literal closed loop. The two paths can be chosen separately, each without self-intersections, winding numbers relative to one another differing by one. The initial approach can be taken simple, entering the local disk only in its final portion. The paths stop inside the open terminal disk. Before the final approach the earlier portions can be kept separated from that disk. All descriptions persist with margins under small perturbations of the initial triple.

For use in (1), cover each path by a finite ordered chain of small coordinate neighborhoods. They can be chosen so that along its corridor, for an earlier path point $s$ and a current terminal variable $a$, the factors $R(a,T;s,b(s))$ and $R(a,T;s,c(s))$ are uniformly regular on the needed charts whenever the root coordinates stay close to $b_0,c_0$. Here is a precise justification. First freeze the two root arguments at their starting values and take the triangle of ordered pairs on the deterministic simple path. Off the diagonal the pullback of $\zeta$ avoids $0,-1,\infty$. At the diagonal one uses the regular germ at zero. The open triangle is simply connected and the regular germ agrees on a whole strip along that diagonal. Compactness gives a finite subdivision, with analytic neighborhoods on consecutive rectangles, also allowing sufficiently small perturbations of the root arguments. Extend the final point to the small terminal disk and allow arbitrary motion therein, using the same regular germ for pairs within the final neighborhood. Thus Brownian paths need only stay in the prescribed successive small neighborhoods for fixed successive time intervals in the $a$ clock. Formula (1) continues along each lifted path in these neighborhoods. For a stochastic path the integrals represent the same local primitives as analytic line integrals, since local holomorphic Itô calculus has zero bilinear correction. Equivalently continue the germs in steps, keeping the old integrals as holomorphic functions of the terminal variable and adding the local final integrals. This use of (1) makes no assumption on the later existence of a connecting tube.

## Observation with uniformly positive probability

Put $M$ equal to the maximum of the two initial supremum norms on the disks of radius $r/4$ about $b_0,c_0$. It is positive by analytic uniqueness. By (2) the supremum of at least one $G_{t_0}$ on radius $r/4$ is at least $\eta M$ for a fixed $\eta>0$. The radial projection of its closed set $\{|G_{t_0}|\ge\eta M\}$ in the annulus covers $[r,2r]$ by the maximum modulus principle. At least one terminal closed disk and one of its two determinations of $F$ therefore have a compact set
\[
 L=\{a\text{ in that disk and annulus}:\ |F(a)|\ge \eta M/2\}
\]
whose radial projection has length bounded below by a fixed positive constant. This assertion uses only the initial profile, before the future path is sampled.

Planar Brownian motion in the $a$ clock has a uniformly positive probability $p$ of following the corresponding corridor, then hitting $L$ in the terminal open disk by a fixed time $T_0$. The finite corridors have positive probabilities by nondegeneracy and the Markov property, also for small perturbations of the starting point. For the terminal disk take normalized length on the radial projection and lift it to $L$ by a measurable selection, for example the smallest polar angle on a fixed small sector. A ball of radius $h$ has mass at most $C h$ by the Lipschitz property of the projection. The disk Green potential of this probability is bounded above uniformly by integrating the logarithmic singularity. It is continuous by the same estimate, zero on the boundary and bounded below positively on compact starting subdisks, because $L$ stays in a fixed compact subdisk. Optional stopping outside $L$ gives the uniform hitting probability. A sufficiently large fixed time cutoff loses arbitrarily little by the finite expected exit time. There are only finitely many corridor choices.

## The clock cost

Use future increments of the $a$ clock after the return. Extend the time-changed planar Brownian motion independently past any finite terminal clock. Write $S$ for the sum of the two future root clocks up to the lifetime. Stop at $S=\delta$, at a root excursion outside fixed small disks about its starting values, at lifetime, at exit from the specified corridor schedule or at the time cutoff. The probability of the root excursion before the clock cutoff is $O(\delta)$ by the stopped $L^2$ maximal inequality. Take the excursion threshold small compared with $r/4$ and the regularity margins above.

Each endpoint germ separately evolves on its initial disk of radius $r/4$, as long as this experiment runs, by
\[
 dY(t)=-Y_t(b)\,db+\int_b^t V(s+\xi)Y(\xi)\,d\xi\,ds
\]
or the same equation anchored at $c$. The pole stays outside the disks with a uniform margin. The equation propagates the germs in the fixed Bergman spaces of the two disks along any finite lifted path by uniqueness, as in N09. A local continuation on the disks agrees on the root neighborhood with the actual continued root germ. With stopping and a clock cap $T_0+\delta$, the N09 Itô estimate, including the maximal inequality, gives
\[
 \mathbb E\sup_{\rm stopped} (|P|^2+|Q|^2)\ \le C M^2 .
\]
All probability estimates here are conditional on the initial data at the return. For each earlier time interval of the corridor, the two integrals in (1) with terminal variable in a slightly enlarged terminal disk are Hilbert-valued stochastic integrals in the Bergman space of that disk. The kernel bound gives by Itô isometry and the maximal inequality a bound $C\delta M^2$ on the expected squared maximal norm, since the root clocks are stopped at total $\delta$. In the last interval use the regular common final kernel. Point evaluation on the smaller closed disk is bounded, so with probability $1-O(\delta)$ the right-hand side of (1) stays below $\eta M/2$ in norm at every eligible terminal hit. One can take the union bound over all the finitely many experiments, stopping each on its own schedule. This avoids choosing any random terminal variable inside a predictable integrand.

Consequently at any such return, with conditional probability at least $p-O(\delta)$, either the remaining $a$ clock is finite or the remaining $b,c$ clocks sum to at least $\delta$. Indeed on a completed good corridor reaching its prescribed $L$ with the small clocks and estimates, (1) contradicts the defining inequality of $L$. Fix $\delta$ making the lower probability positive. At stopping times tending to the lifetime on the recurrent event, conditional probabilities of infinite remaining $a$ clock together with remaining root clocks less than $\delta$ must tend to one there, contradicting this bound. For detail, use an increasing exhaustion by finite stopped compact times and then the first eligible chart visits after those times. On the desired event, the visits occur before lifetime and the root clocks have finite limits. Conditional convergence for any fixed event follows by martingale convergence on the exhaustion. Apply this also to each event that the final root clocks are less than their values at the $m$th exhaustion time plus $\delta$, then take the countable union in $m$. Visits may be implemented using slightly smaller open charts or countable testing times. This proves the claim.

## Actual obstruction

NBM-1 supplies the analytic profiles on the first inward part, where the $a$ clock is already finite. After an exit on a nonphysical continuation it does not guarantee a fixed-radius analytic cap, a compatible joining arc, or matching determinations on recurrent visits. Integrating a coefficient $f(s)/(s+t)$ around a past circuit can insert $2\pi i f(-t)$ when the residue formula applies. Thus no general fixed-radius assertion follows from distance to the *current* pole alone. In the present system the endpoint forcing is constrained by both moving roots. The elementary residue example does not prove such an obstruction occurs for that system. Also, if the two markings differ by a nonremovable correction, the ordinary second zero in (1) is unavailable. The lemma does not exclude mixed-incidence matches and uses no purity claim.
