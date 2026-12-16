# N169. A dichotomy in whole projected fibers close to a height maximum

This note concerns the unresolved single axial puncture alternative only. We use the two actual fields in R2243, with $a=z+i\rho,\ b=z-i\rho$, $a$ the first complex height. The joint curves are taken on the actual two-sheet radial cover of $(\mathbb C^*)^2$. One can take their full reduced one-dimensional part, or a closed union of components. The maxima and the comparison roots must use the same union. We retain all the modes and the fixed coefficient-one plane and its continued conjugate. The conclusion concerns heights, without a multiplicity bound at any one height.

Let $G_*(v)=\log M(e^v)$ be the logarithmic height maximum of N119. Assume it has unbounded slope, and use its normal scales $v\to\infty$, $\beta=G_{*,+}'(v)$, $s=\exp G_*(v)$. Thus $\beta\to\infty$, and for every fixed $D$
\[
        G_*(v+x/\beta)=\log s+x+o(1),\qquad |x|\le D.
\]
Choose any $b_0$ with $|\log |1/b_0|-v|=o(1/\beta)$ and a joint height $a_0$ there with $|a_0|/s\to1$. Write $\gamma=a_0/|a_0|$. For the coordinate
\[
                 b(u)=b_0\exp(-u/\beta)
\]
we have the deterministic bound $|a|\le (1+o(1))s\exp(\Re u)$ for *every* joint root on any fixed compact $u$-disk.

Here is one extra condition on the sequence, denoted by (C). For **one** fixed sign $\sigma$ and some finite $C_0$ the actual weighted scattered derivative $H_\sigma(t,b_0)=\partial_t(\sqrt{t-b_0}\,s_\sigma(t,b_0))$ of N135 satisfies
\[
 \limsup\frac1s\log^+
     \left(\int_{R<|t|<Cs}|H_\sigma(t,b_0)|^4\,dA(t)\right)^{1/4}
                      \le C_0                                         \tag{C}
\]
on the two-turn cone, for every fixed $C>0$ with the **same** $C_0$, where $R>4$ is fixed. This holds for example if $L(1/|b_0|)=O(s)$ for the null maximum of N119. In fact the series and disk multiplier estimates of N119 apply with $|y|^2=|t/b_0|\to\infty$ and scaled radial argument $O_C(\sqrt{s|b_0|})$; the radial factor and all polynomial costs are $\exp(o_C(s))$. Cauchy estimates from a larger annulus give the same bound on the derivative, using a slightly smaller fixed inner radius for the initial estimate. The reflected series has the same disk maximum. Neither (C) nor comparability of the maxima is assumed on a general physical end.

**Claim.** Under (C), for each fixed $\alpha>0$,
\[
           \sup_{a'\text{ over }b_0,\ |a'|\ge s^\alpha}
              \left|\frac{a'}{s}-\gamma\right|\ \longrightarrow 0,     \tag{1}
\]
with zero for an empty supremum. Thus every root over such a point either has subpower size or agrees even in complex phase with the maximum to relative $o(1)$. There is no assertion that a second root exists. There are two other restrictions proved below. The near-maximal root follows the whole exponential law along a common projected Brownian path, even without (C). Under (C) this dichotomy holds uniformly over every compact scaled disk, with a constant number of high sheets there.

## 1. Following the same near-maximal root

Run standard planar Brownian motion $u$ started at zero, stopped on leaving a fixed disk. For each individual regular starting root the projected motion lifts on the joint normalization through this stop almost surely. Indeed the projected $b$ lies in a compact subannulus of the punctured plane at each fixed scale. The height bound gives convergence of the bounded time-changed planar motion $a$ in the event of early loss and excludes convergence to 0 by polarity. Local normalization on compact subsets of the punctured product permits continuation at the limit outside countably many polar critical values. The stopping point on the disk boundary also avoids those values almost surely. One may perturb initial values away from critical projections. For any two chosen initial roots the local finite normalization charts allow perturbation to a common regular projected value, with the two heights as close to the initial ones as desired, by openness of the nonconstant projections. Condition (C) persists by sufficiently small perturbations, using continuity on the compact annuli at that scale and a diagonal choice. All subsequent assertions involving Brownian lifts refer to regular starts or these approximating starts.

Along the lift of $a_0$,
\[
                    F_1(u)=\frac{a(u)}{s\gamma e^u}
\]
is a bounded complex martingale of modulus at most $1+o(1)$, with initial value tending to 1. Consequently $\sup|F_1-1|\to0$ in probability, including all times before the disk exit, by the second moment and maximal inequality. This is a statement about a single continuing root and does not choose a different maximizing root in each fiber.

## 2. The running estimate down to a fixed height cutoff

For any other given root $a'$ stop its lift on reaching $|a'|=R+3$ or the disk exit, whichever comes first. In the disk $|u|<D$, write $p(t)=-\sigma k\Im t/2$. We claim, uniformly up to this stop,
\[
 \log^+\sup_{R+2<|t|\le C s}(|G_\sigma(t,b)|+|H_\sigma(t,b)|)
   \le \max\left\{C_0s,\,0,\,\sup_{\text{earlier and current}}p(a')\right\}
                      +o_{\Pr}(s),                                   \tag{2}
\]
for every fixed $C$, where $G_\sigma=\sqrt{t-b}\,s_\sigma$. Both determinations are included. Apply N135 with $L=2e^D$ as the upper band constant and the cone enlarged for $L$ and $C$. The only lower band requirement to change is smoothing of the distance in the weight. Take $\delta_s=2|b_0|$ in that estimate, and $\eta=\sqrt{\max(\delta_s,s^{-1/2})/s}$. The expected real-part clocks of $a'$ and $b$ are $O_D(s^2)$ and $O(\delta_s^2)$ by their bounds. For the intrinsic distance $d$ in N135 one has
\[
                 |d(a',t)-|t||\le |a'|+O_R(1)
\]
by the path at the inner rim. For $|a'|\le 3/\eta$ use the weight distance $|t|$ instead of the convolution of $d$ in $a'$. Between $3/\eta$ and $4/\eta$ interpolate to that convolution of radius $1/\eta$ with a smooth radial cutoff. On this transition both choices differ from $d$ by $O(1/\eta)$ and have gradient $O(1)$ and second derivatives $O(\eta)$ in $a'$ by the convolution estimate of N135, so the combined weight has the same bounds. The enlarged outer cone keeps the convolution away from its outer edge. The fourth-norm primitive inequality of N135 uses only $|a'|\ge R+1$, $|a'|\le Ls$ and comparison to the unsmoothed distance. In particular its estimate near the inner edge uses an integral of $(|t|-R)^{-1/2}$ along the radial segments or the chord staying at least 1 from the edge. It still applies. The real logarithm estimate there gives an upper error controlled by a martingale and drift with expected bracket and expected drift bound
\[
                   O_D(\eta^2 s^2+\eta^{-2}\delta_s^2)=o(s).
\]
The initial fourth norm is covered by (C), and conversion back to the unweighted norm costs $o(s)$ in the logarithm. This proves (2). It uses $G_{\sigma,tb}=(-k^2/4+1/[4(t-b)^2])G_\sigma$ and $G_\sigma(a',b)=-\sqrt{a'-b}\exp(\sigma ik(a'+b)/2)$ at the actual joint point.

## 3. A sequence of near-extreme directional records

Assume (1) false along a sequence, with $|a'_0|\ge s^\alpha$ but $|a'_0/(s\gamma)-1|\ge c>0$. Reduce $\alpha$ if necessary so that $0<\alpha<1$. For each fixed $D$ the probability that the second lift reaches the disk exit before the lower height cutoff is at least $\alpha-o(1)$. This follows by optional stopping of $\log(|a'|/(R+3))$, zero at the lower cutoff and at most $\log s+D+O_R(1)$ otherwise. The logarithm is harmonic and bounded on this stopped band at every scale.

Fix a small $\epsilon>0$. With probability greater than $1-\alpha/4$ before exit of a sufficiently large fixed disk $|u|<D$, there is a time $h$ with the following properties. Write $q=\Re u(h)$. Then
\[
 \begin{split}
    & (k/2)e^q>2(C_0+1),\qquad
          -\sigma\Im(\gamma e^{i\Im u(h)})>1-\epsilon^2,\\
    &\Re u(t)\le q\quad(t\le h),\\
    &\Re u(t)>q-2\epsilon^2,\ t\le h
        \quad\Longrightarrow\quad
          |\gamma e^{i\Im u(t)}+\sigma i|<4\epsilon .                 \tag{3}
 \end{split}
\]
To see this for unbounded planar motion, use first hits of successively larger real levels $q_j$ spaced by 3, starting each trial from the first hit of $q_j-2$. Before the trial the real part is at most $q_j-2$. In the trial force a vertical displacement of length at most $\pi$ to the desired argument, keeping the real part near $q_j-2$, then a straight horizontal move slightly beyond $q_j$. A sufficiently narrow fixed tube guarantees (3) at the first hit of $q_j$. Its probability is bounded below independently of the initial argument by compactness and the Brownian tube probability. The strong Markov property gives the result after finitely many trials. The path up to the last first hit is almost surely bounded, so a sufficiently large $D$ works uniformly (also for varying $\gamma$). No terminal sampling is assumed to be independent of survival of the second lift.

On the event in (3) and survival of the second lift, use (2) at $h$ and the first actual zero there. The left side of (2) is at least
\[
            p(a(h))+O(\log s)\ \ge\
               (k/2)s e^q(1-\epsilon^2-o_{\Pr}(1)).
\]
Choose $C>2 e^D$. Hence, except with probability $o(1)$, at some $t\le h$ one has
\[
       -\sigma\Im\frac{a'(t)}{s e^q}\ \ge\ 1-\tfrac32\epsilon^2 .
\]
The modulus bound on $a'$ forces $\Re u(t)>q-2\epsilon^2$ for small fixed $\epsilon$ and large $s$. Then (3) forces
\[
             \left|\frac{a'(t)}{s\gamma e^{u(t)}}-1\right|
                       \le 10\epsilon.
\]
In particular the probability of reaching this disk around 1 is at least $\alpha/2$ for large $s$. But $F_2=a'/(s\gamma e^u)$ stopped at the cutoff and the disk exit is a conformal local martingale in $|F_2|\le 1+o(1)$. By optional stopping of $\log|F_2-1|$ up to that hit, this probability is at most
\[
                      \frac{\log(3/c)}{\log(3/(10\epsilon))}.
\]
For $\epsilon$ sufficiently small this is a contradiction. The disk radius $D$ depends on $\epsilon,\alpha,C_0$ but is fixed before the scale limit. This proves (1).

## 4. A deterministic bound on the whole disk

For every fixed $D$ and every $C$,
\[
 \limsup \sup_{|u|\le D}\frac1s\log^+
  \left(\int_{R<|t|<Cs}|H_\sigma(t,b(u))|^4dA(t)\right)^{1/4}
                \le \max(C_0,(k/2)e^D).                               \tag{4}
\]
Indeed, stop the near-maximizing lift upon exiting $|u|<D+\delta$, or on the lower cutoff. The latter event has probability tending to zero by §1. The proof of (2) gives the same logarithmic bound also for the integrated fourth norm on the entire cone before the stopping time, since removing the weight costs $o(s)$. Use $\max(C_0,(k/2)e^{D+\delta})$ on the right with any fixed positive slack. With probability tending to one the process never exceeds this bound up to the disk exit. The logarithm of the norm with positive part is continuous subharmonic in $u$, by its analytic Banach-space representation, with the two determinations on the fixed cone. Any point in the smaller closed disk exceeding that bound belongs to an open connected superlevel extending to the larger circle in closure, by the maximum principle. Its probability of intersection by the path before the disk exit has a uniform positive lower bound. For detail take a ball of radius $\delta/2$ about the point, drive Brownian motion into a much smaller concentric ball by the straight tube from 0, then form a subloop of nonzero winding about the point in an intermediate annulus as in N139. The probabilities are bounded below uniformly for centers in the smaller disk. The superlevel crosses this annulus. This proves (4) on removing the slack and sending $\delta\downarrow0$. For initially critical points the same argument with a freely small perturbation works in a slightly larger disk centered at the perturbed base point, then one sends the fixed disk margin to zero.

## 5. Uniform complex phase and the local finite divisor

We now claim
\[
 \sup_{\substack{|u|\le D,\ a'\text{ over } b(u)\\ |a'|\ge s^\alpha}}
                  |a'/(s\gamma e^u)-1|\ \longrightarrow0              \tag{5}
\]
for every fixed $D,\alpha>0$. One should not simply reselect a maximum over the prescribed $u$. For starts at $u_*$ anywhere in the indicated disk use the survival argument of §3 in a sufficiently large fixed disk centered at 0, with lower probability still $\alpha-o(1)$. Condition (4) gives a common finite new initial cost in (2). Use trials through first hits of vertical lines $\Re u=q_j>D+3$ as in (3), chosen so the cost is less than half the terminal leading comparison. A uniform finite number of trials and a sufficiently large disk again work for all starts. At each of these finitely many first hits one needs a near-maximal first root there. It suffices to have this with probability tending to one, without specifying its past.

In fact on each fixed segment of such a line the length of the set on which **no** root satisfies $|a/(s\gamma e^u)-1|<\eta$ tends to zero for every $\eta>0$. Run the original near-maximizing lift from zero to the first hit of the line or the exit of an arbitrarily large fixed disk enclosing the segment. Section 1 applies. Unstopped first-line hits have the planar half-plane Poisson density $q_j/(\pi(q_j^2+y^2))$ on the line for imaginary coordinate $y$. This bounds length on the segment by a constant times hit probability, and the loss from the disk exit tends to zero as the disk radius tends to infinity. At an initially critical point use the perturbations of §1 and start arbitrarily near zero in the original $u$ coordinates. The near-maximum condition is measurable by local openness and continuity on the normalized curve. For the new trials from $u_*$ the first-line density is uniformly bounded since $q_j>D+3$. Thus all the hits inside the chosen trial disk have an available near-maximal root except with probability $o(1)$ for fixed $\eta$, which may be taken much smaller than $\epsilon^2$. This is enough for §3 because the left side of (2) controls both determinations at **all** first heights in the tested annulus. The same log stopping inequality for $F_2$ proves (5). Perturbations of a violating root may use $s^{\alpha/2}$ as the lower bound.

In particular on each fixed disk the part of the joint normalization with $|a|>s^{1/2}$ is finite proper over the disk for all sufficiently large scales. The uniform upper bound and (5) keep it in a compact subannulus and away from the cutoff over every compact; properness of local normalization on the finite radial cover completes the argument. It has a constant positive degree $d_s$, counting multiplicity, because no projection is constant and the starting root is high. Thus it is nonempty in **every** fiber here. Its mean $A_s(u)=d_s^{-1}\sum a_j(u)$ is holomorphic, with
\[
                  A_s/(s\gamma e^u)\to1
\]
locally uniformly, also with derivatives in $u$. The statement on all fixed disks means the radius can tend to infinity sufficiently slowly. No growth bound on $d_s$ was used.

The use of the exact single plane in (2) and the first actual zero in (3) is essential. Any change of illumination entering the moving Dirichlet value needs a new estimate. The proof does not infer (C) on an unrestricted puncture and gives no global covering statement.
